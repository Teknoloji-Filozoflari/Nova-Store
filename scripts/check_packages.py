#!/usr/bin/env python3
"""Check that package names in the catalog exist in their package manager.

Package names come from `install_command` and from the `<manager>: …` lines in
`install_notes`. The list of names that really exist is produced on a host that
has the package manager (see .github/workflows/packages.yml) and passed in
with --available, one name per line.

Usage:
  python3 scripts/check_packages.py --list pacman
      print "app_id<TAB>package" for every pacman name in the catalog
  python3 scripts/check_packages.py --manager pacman --available pacman.txt
      exit 1 and list every catalog name missing from pacman.txt
"""

from __future__ import annotations

import argparse
import re
import shlex
import sys
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    import tomli as tomllib  # type: ignore

ROOT = Path(__file__).resolve().parents[1]

# Words in an install line that are not package names.
SKIP = {
    "sudo", "apt", "apt-get", "dnf", "pacman", "brew", "install", "-S", "-Sy",
    "-y", "--noconfirm", "--needed", "--cask", "nix", "profile",
}
NOTE_LINE = re.compile(r"^\s*(apt|dnf|pacman|brew|nix)\s*:\s*(.+)$", re.I)


def names_from_argv(manager: str, argv: list[str]) -> list[str]:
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


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--list", metavar="MANAGER", help="print app id and package name pairs")
    parser.add_argument("--manager", choices=["apt", "dnf", "pacman", "brew", "nix"])
    parser.add_argument("--available", type=Path, help="file with existing package names, one per line")
    args = parser.parse_args()

    if args.list:
        for app_id, name in catalog_names(args.list):
            print(f"{app_id}\t{name}")
        return 0
    if not (args.manager and args.available):
        parser.error("--manager and --available go together")

    available = set(args.available.read_text(encoding="utf-8").split())
    pairs = catalog_names(args.manager)
    missing = [(a, n) for a, n in pairs if n not in available]
    for app_id, name in missing:
        print(f"::error::{args.manager}: '{name}' not found (app {app_id})")
    print(f"{args.manager}: {len(pairs) - len(missing)}/{len(pairs)} package names found")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
