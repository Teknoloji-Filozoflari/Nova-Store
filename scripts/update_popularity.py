#!/usr/bin/env python3
"""Refresh metadata/popularity.json: GitHub stars and Homebrew install counts.

For each app:
  - stars: stargazers of the GitHub repository found in `source` (or in a
    github.com link inside install_notes when `source` is a homepage)
  - installs: Homebrew installs over the last 365 days for its brew formula
    (public analytics at formulae.brew.sh), a rough "most installed" signal

Runs in .github/workflows/popularity.yml with GITHUB_TOKEN. Apps without a
GitHub repository or brew formula simply have no value for that field.

Usage:
  GITHUB_TOKEN=… python3 scripts/update_popularity.py
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    import tomli as tomllib  # type: ignore

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "metadata" / "popularity.json"
GH_REPO = re.compile(r"https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)")
BREW_LINE = re.compile(r"^\s*brew\s*:\s*brew install\s+([^\s]+)", re.M)
BREW_ANALYTICS = "https://formulae.brew.sh/api/analytics/install-on-request/365d.json"


def get_json(url: str, token: str | None = None) -> dict | list | None:
    headers = {"User-Agent": "nova-store-popularity", "Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (404, 451):
                return None
            if e.code in (403, 429) and attempt < 2:
                time.sleep(30)
                continue
            raise
    return None


def github_repo(app: dict) -> str | None:
    for text in (app.get("source", ""), app.get("install_notes", "")):
        m = GH_REPO.search(text or "")
        if m:
            owner, repo = m.group(1), m.group(2).removesuffix(".git")
            return f"{owner}/{repo}"
    return None


def brew_installs() -> dict[str, int]:
    data = get_json(BREW_ANALYTICS) or {}
    out: dict[str, int] = {}
    for item in data.get("items", []):
        try:
            out[item["formula"]] = int(str(item["count"]).replace(",", ""))
        except (KeyError, ValueError):
            continue
    return out


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print("GITHUB_TOKEN is not set", file=sys.stderr)
        return 1
    installs = brew_installs()
    result: dict[str, dict[str, int]] = {}
    repos_done: dict[str, int | None] = {}
    for path in sorted((ROOT / "apps").glob("*/*.toml")):
        with path.open("rb") as fh:
            app = tomllib.load(fh)
        entry: dict[str, int] = {}
        repo = github_repo(app)
        if repo:
            if repo not in repos_done:
                info = get_json(f"https://api.github.com/repos/{repo}", token)
                repos_done[repo] = info.get("stargazers_count") if isinstance(info, dict) else None
            if repos_done[repo] is not None:
                entry["stars"] = repos_done[repo]
        formula = None
        if app.get("install_method") == "brew" and app.get("install_command"):
            formula = app["install_command"][-1]
        else:
            m = BREW_LINE.search(app.get("install_notes") or "")
            formula = m.group(1) if m else None
        if formula and formula.split("/")[-1] in installs:
            entry["installs"] = installs[formula.split("/")[-1]]
        if entry:
            result[app["id"]] = entry
    OUT.write_text(json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(result)} apps, {len(repos_done)} repositories")
    return 0


if __name__ == "__main__":
    sys.exit(main())
