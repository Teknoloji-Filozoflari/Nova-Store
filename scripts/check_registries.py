#!/usr/bin/env python3
"""Check cargo / pipx / uv / pip / npm package names against their registries.

Names come from `install_command` and from `cargo:` / `pipx:` / `uv:` / `pip:`
/ `npm:` lines in `install_notes`. Each name is looked up on crates.io, PyPI or
the npm registry. A name that does not exist is an error.

A name that exists but whose registry entry points at a different GitHub
repository than the app's `source` is printed as a warning: that is how
same-name mix-ups show up (a crate called `dog` that is not the DNS client).
Fix it, or list `app_id:name` in metadata/registry-allow.txt after checking by
hand that the package really is the app.

Usage:
  python3 scripts/check_registries.py            # all registries
  python3 scripts/check_registries.py --only npm
"""

from __future__ import annotations

import argparse
import json
import re
import shlex
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    import tomli as tomllib  # type: ignore

ROOT = Path(__file__).resolve().parents[1]
ALLOW = ROOT / "metadata" / "registry-allow.txt"
UA = "Nova-Store catalog check (https://github.com/Teknoloji-Filozoflari/Nova-Store)"
NOTE = re.compile(r"^\s*(cargo|pipx|uv|pip|npm)\s*:\s*(.+)$", re.I)
REGISTRY = {"cargo": "crates.io", "pipx": "pypi", "uv": "pypi", "pip": "pypi", "npm": "npm"}
# Flags that take a value (the value is not a package name).
CARGO_VALUE_FLAGS = {"--bin", "--version", "--features", "-F", "--root", "--branch", "--tag", "--rev", "--target", "--profile"}
GH = re.compile(r"github\.com[/:]([^/\s]+)/([^/\s#?]+?)(?:\.git)?(?:[/#?].*)?$", re.I)


def split(text: str) -> list[str]:
    try:
        return shlex.split(text)
    except ValueError:
        return text.split()


def names(manager: str, argv: list[str]) -> list[str]:
    for stop in ("&&", "||", ";", "|", "veya", "or", "("):
        if stop in argv:
            argv = argv[: argv.index(stop)]
    if manager == "cargo":
        if "--git" in argv or "--path" in argv or "install" not in argv:
            return []
        out, skip = [], False
        for tok in argv[argv.index("install") + 1 :]:
            if skip:
                skip = False
                continue
            if tok in CARGO_VALUE_FLAGS:
                skip = True
                continue
            if tok.startswith("-"):
                continue
            out.append(tok.split("@", 1)[0])
        return out
    if manager == "npm":
        verbs = [i for i, t in enumerate(argv) if t in ("install", "i")]
        if not verbs:
            return []
        out = []
        for tok in argv[verbs[0] + 1 :]:
            if tok.startswith("-"):
                continue
            base = tok[1:] if tok.startswith("@") else tok
            out.append(("@" if tok.startswith("@") else "") + base.split("@", 1)[0])
        return out
    # pipx / uv / pip
    if "install" not in argv:
        return []
    out = []
    for tok in argv[argv.index("install") + 1 :]:
        if tok.startswith("-"):
            continue
        out.append(re.split(r"[\[<>=!~ ]", tok, maxsplit=1)[0])
    return out[:1] if manager in ("pip",) else out


def catalog() -> list[tuple[str, str, str, str]]:
    """(app_id, registry, name, source)"""
    found = []
    for path in sorted((ROOT / "apps").glob("*/*.toml")):
        with path.open("rb") as fh:
            app = tomllib.load(fh)
        pairs = []
        method = app.get("install_method")
        if method in REGISTRY and app.get("install_command"):
            pairs += [(method, n) for n in names(method, list(app["install_command"]))]
        for line in (app.get("install_notes") or "").splitlines():
            m = NOTE.match(line)
            if m:
                mgr = m.group(1).lower()
                pairs += [(mgr, n) for n in names(mgr, split(m.group(2)))]
        seen = set()
        for mgr, name in pairs:
            key = (REGISTRY[mgr], name.lower())
            if key in seen or not name:
                continue
            seen.add(key)
            found.append((app["id"], REGISTRY[mgr], name, app.get("source", "")))
    return found


def fetch(url: str) -> dict | None:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as err:
            if err.code == 404:
                return None
            if attempt == 2:
                raise
        except urllib.error.URLError:
            if attempt == 2:
                raise
        time.sleep(2 * (attempt + 1))
    return None


def lookup(registry: str, name: str) -> tuple[bool, list[str]]:
    """(exists, repository URLs the registry lists)"""
    if registry == "crates.io":
        time.sleep(1)  # crates.io crawler policy: at most 1 request per second
        data = fetch(f"https://crates.io/api/v1/crates/{urllib.parse.quote(name)}")
        if not data:
            return False, []
        c = data.get("crate", {})
        return True, [u for u in (c.get("repository"), c.get("homepage")) if u]
    if registry == "pypi":
        data = fetch(f"https://pypi.org/pypi/{urllib.parse.quote(name)}/json")
        if not data:
            return False, []
        info = data.get("info", {})
        urls = [info.get("home_page") or ""] + list((info.get("project_urls") or {}).values())
        return True, [u for u in urls if u]
    data = fetch(f"https://registry.npmjs.org/{urllib.parse.quote(name, safe='@')}")
    if not data:
        return False, []
    repo = data.get("repository")
    url = repo.get("url") if isinstance(repo, dict) else repo
    return True, [u for u in (url, data.get("homepage")) if u]


def slug(url: str) -> str | None:
    m = GH.search(url or "")
    return f"{m.group(1)}/{m.group(2)}".lower() if m else None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--only", choices=["crates.io", "pypi", "npm"])
    parser.add_argument("--list", action="store_true", help="print the names only, no lookups")
    args = parser.parse_args()
    allow = set()
    if ALLOW.exists():
        allow = {l.split("#", 1)[0].strip() for l in ALLOW.read_text(encoding="utf-8").splitlines()} - {""}

    rows = [r for r in catalog() if not args.only or r[1] == args.only]
    if args.list:
        for app_id, reg, name, _ in rows:
            print(f"{app_id}\t{reg}\t{name}")
        return 0
    missing = 0
    for app_id, reg, name, source in rows:
        ok, urls = lookup(reg, name)
        if not ok:
            missing += 1
            print(f"::error::{reg}: '{name}' not found (app {app_id})")
            continue
        want = slug(source)
        have = {s for s in map(slug, urls) if s}
        if want and have and want not in have and f"{app_id}:{name}" not in allow:
            print(f"::warning::{reg}: '{name}' (app {app_id}) points at {', '.join(sorted(have))}, app source is {want}")
    print(f"{len(rows) - missing}/{len(rows)} registry names found")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
