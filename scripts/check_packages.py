#!/usr/bin/env python3
"""Check that package names in the catalog exist in their package manager.

Package names come from `install_command` and from the `<manager>: …` lines in
`install_notes`. The list of names that really exist is produced on a host that
has the package manager (see .github/workflows/packages.yml) and passed in
with --available, one name per line.

Usage:
  python3 scripts/check_packages.py --manager aur
      check every `AUR: paru -S NAME` line against the AUR RPC
  python3 scripts/check_packages.py --list pacman
      print "app_id<TAB>package" for every pacman name in the catalog
  python3 scripts/check_packages.py --manager pacman --available pacman.txt
      exit 1 and list every catalog name missing from pacman.txt
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import shlex
import sys
import urllib.parse
import urllib.request
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    import tomli as tomllib  # type: ignore

ROOT = Path(__file__).resolve().parents[1]

# Words in an install line that are not package names.
SKIP = {
    "sudo", "apt", "apt-get", "dnf", "pacman", "brew", "install", "-S", "-Sy",
    "-y", "--noconfirm", "--needed", "--cask", "nix", "profile", "/",
    "paru", "yay",
}
NOTE_LINE = re.compile(r"^\s*(apt|dnf|pacman|brew|nix|aur)\s*:\s*(.+)$", re.I)


AUR_GIT = re.compile(r"aur\.archlinux\.org/([A-Za-z0-9@._+-]+?)\.git$")


def names_from_argv(manager: str, argv: list[str]) -> list[str]:
    if manager == "aur":
        # `paru -S NAME` / `yay -S NAME` (first name after -S only: the rest of
        # the line may be prose such as "veya yay -S NAME"), or a bootstrap
        # `git clone https://aur.archlinux.org/NAME.git`.
        if "-S" in argv:
            rest = [a for a in argv[argv.index("-S") + 1 :] if not a.startswith("-")]
            return rest[:1]
        return [m.group(1) for a in argv if (m := AUR_GIT.search(a))][:1]
    if manager == "nix":
        return [a.split("#", 1)[1] for a in argv if a.startswith("nixpkgs#")]
    out = []
    for tok in argv:
        if tok in SKIP or tok.startswith("-"):
            continue
        if tok in {"&&", "||", ";", "|"}:
            break
        out.append(tok)
    return out


def catalog_names(manager: str) -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    for path in sorted((ROOT / "apps").glob("*/*.toml")):
        with path.open("rb") as fh:
            app = tomllib.load(fh)
        names: list[str] = []
        if app.get("install_method") == manager and app.get("install_command"):
            names += names_from_argv(manager, app["install_command"])
        for line in (app.get("install_notes") or "").splitlines():
            m = NOTE_LINE.match(line.split("#", 1)[0] if manager != "nix" else line)
            if not m or m.group(1).lower() != manager:
                continue
            try:
                argv = shlex.split(m.group(2))
            except ValueError:
                argv = m.group(2).split()
            names += names_from_argv(manager, argv)
        for name in dict.fromkeys(names):
            # brew taps (owner/tap/name) are outside homebrew-core: not checked.
            if manager == "brew" and name.count("/") >= 2:
                continue
            found.append((app["id"], name))
    return found


def suggest_missing(manager: str, available: set[str]) -> None:
    """Apps that have no `manager` line yet, but whose package name on another
    distro (or whose id) exists in `available`: print a ready-to-add note line."""
    templates = {
        "apt": "apt: sudo apt install {}",
        "dnf": "dnf: sudo dnf install {}",
        "pacman": "pacman: sudo pacman -S {}",
    }
    have = {a for a, _ in catalog_names(manager)}
    other: dict[str, list[str]] = {}
    for mgr in ("pacman", "apt", "dnf", "brew"):
        if mgr == manager:
            continue
        for app_id, name in catalog_names(mgr):
            other.setdefault(app_id, []).append(name)
    for path in sorted((ROOT / "apps").glob("*/*.toml")):
        with path.open("rb") as fh:
            app = tomllib.load(fh)
        if app["id"] in have or not app.get("install_method") or app["install_method"] == "manual":
            continue
        cands = other.get(app["id"], []) + [app["id"], app.get("executable", "")]
        hit = next((c for c in dict.fromkeys(cands) if c and c in available), None)
        if hit:
            print(f"SUGGEST\t{app['id']}\t{templates[manager].format(hit)}")


def aur_names(names: list[str]) -> set[str]:
    found: set[str] = set()
    for i in range(0, len(names), 100):
        query = urllib.parse.urlencode([("arg[]", n) for n in names[i : i + 100]])
        with urllib.request.urlopen(f"https://aur.archlinux.org/rpc/v5/info?{query}", timeout=30) as resp:
            data = json.load(resp)
        found |= {r["Name"] for r in data.get("results", [])}
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--list", metavar="MANAGER", help="print app id and package name pairs")
    parser.add_argument("--manager", choices=["apt", "dnf", "pacman", "brew", "nix", "aur"])
    parser.add_argument("--available", type=Path, help="file with existing package names, one per line")
    parser.add_argument("--suggest", action="store_true", help="print close matches for missing names")
    parser.add_argument("--suggest-missing", action="store_true", help="print note lines for apps that lack this manager")
    parser.add_argument("--aur", action="store_true", help="for pacman: also say whether a missing name is in the AUR")
    args = parser.parse_args()

    if args.list:
        for app_id, name in catalog_names(args.list):
            print(f"{app_id}\t{name}")
        return 0
    if args.manager == "aur" and not args.available:
        # `AUR: paru -S NAME` lines: ask the AUR RPC whether NAME exists.
        pairs = catalog_names("aur")
        available = aur_names(sorted({n for _, n in pairs})) if pairs else set()
    elif not (args.manager and args.available):
        parser.error("--manager and --available go together")
    else:
        available = set(args.available.read_text(encoding="utf-8").split())
        pairs = catalog_names(args.manager)
    if args.suggest_missing:
        suggest_missing(args.manager, available)
        return 0
    missing = [(a, n) for a, n in pairs if n not in available]
    in_aur: set[str] = set()
    if args.aur and missing:
        in_aur = aur_names(sorted({n for _, n in missing}))
    for app_id, name in missing:
        hint = ""
        if args.suggest:
            close = difflib.get_close_matches(name, available, n=4, cutoff=0.75)
            close += sorted(a for a in available if a.startswith(name + "-") or a.endswith("-" + name))[:3]
            hint = f" · close: {', '.join(dict.fromkeys(close)) or '-'}"
        if name in in_aur:
            hint += " · in AUR"
        print(f"::error::{args.manager}: '{name}' not found (app {app_id}){hint}")
    print(f"{args.manager}: {len(pairs) - len(missing)}/{len(pairs)} package names found")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
