#!/usr/bin/env python3
"""Regenerate the README app index from apps/**/*.toml.

Rewrites three generated parts of README.md and keeps every other line:
  - the "**N apps** across M categories · Trust …" summary line
  - the "## Table of contents" table
  - everything from "## Catalog" to the end of the file

Usage:
  python3 scripts/build_readme.py          # rewrite README.md
  python3 scripts/build_readme.py --check  # exit 1 when README.md is stale
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    import tomli as tomllib  # type: ignore

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"


def load_categories() -> list[dict]:
    data = tomllib.loads((ROOT / "metadata" / "categories.toml").read_text(encoding="utf-8"))
    return data["categories"]


def load_apps() -> list[dict]:
    apps = []
    for path in sorted((ROOT / "apps").glob("*/*.toml")):
        with path.open("rb") as fh:
            apps.append(tomllib.load(fh))
    return apps


def cell(text: str) -> str:
    return " ".join(text.split()).replace("|", "\\|")


def render(readme: str) -> str:
    categories = load_categories()
    apps = load_apps()
    by_cat: dict[str, list[dict]] = {c["id"]: [] for c in categories}
    for app in apps:
        by_cat.setdefault(app["category"], []).append(app)
    trust = Counter(a["trust_class"] for a in apps)

    summary = (
        f"**{len(apps)} apps** across {len(categories)} categories · "
        + "Trust "
        + " · ".join(f"{k} {trust.get(k, 0)}" for k in "ABCD")
    )
    readme = re.sub(r"^\*\*\d+ apps\*\* across .*$", summary, readme, count=1, flags=re.M)

    toc = ["## Table of contents", "", "| Category | Apps | Focus |", "|----------|-----:|-------|"]
    for c in categories:
        toc.append(f"| [{c['nova_label']}](#{c['id']}) | {len(by_cat[c['id']])} | {c['description']} |")
    readme = re.sub(
        r"^## Table of contents\n.*?(?=^## )",
        "\n".join(toc) + "\n\n",
        readme,
        count=1,
        flags=re.M | re.S,
    )

    out = ["## Catalog", ""]
    for c in categories:
        out += [f'<a id="{c["id"]}"></a>', "", f"### {c['nova_label']}", "", c["description"], ""]
        out += ["| App | Description | Trust | Install |", "|-----|-------------|:-----:|---------|"]
        for a in sorted(by_cat[c["id"]], key=lambda a: a["name"].lower()):
            out.append(
                f"| [{cell(a['name'])}]({a['source']}) | {cell(a['description'])} "
                f"| {a['trust_class']} | `{a['install_method']}` |"
            )
        out.append("")
    head, sep, _ = readme.partition("## Catalog")
    if not sep:
        raise SystemExit("README.md has no '## Catalog' heading")
    return head + "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail when README.md is out of date")
    args = parser.parse_args()
    current = README.read_text(encoding="utf-8")
    fresh = render(current)
    if args.check:
        if fresh != current:
            print("README.md is stale: run python3 scripts/build_readme.py", file=sys.stderr)
            return 1
        print("README.md is up to date")
        return 0
    README.write_text(fresh, encoding="utf-8")
    print("README.md written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
