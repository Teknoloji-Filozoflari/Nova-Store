#!/usr/bin/env python3
"""Aggregate apps/*.toml into metadata/catalog.json for signed publish."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    import tomli as tomllib  # type: ignore

ROOT = Path(__file__).resolve().parents[1]
APPS_DIR = ROOT / "apps"
OUT_DEFAULT = ROOT / "metadata" / "catalog.json"
CATEGORIES = (
    "ai",
    "git",
    "files",
    "development",
    "editors",
    "system",
    "panels",
    "networking",
    "containers",
    "database",
    "security",
    "media",
    "messaging",
    "productivity",
    "games",
    "screensavers",
    "web",
    "daily",
    "cloud",
    "shells",
    "packages",
)


def git_sha() -> str | None:
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            cwd=ROOT,
            text=True,
            stderr=subprocess.DEVNULL,
        )
        return out.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def load_apps() -> list[dict]:
    apps: list[dict] = []
    for cat in CATEGORIES:
        for path in sorted((APPS_DIR / cat).glob("*.toml")):
            with path.open("rb") as fh:
                data = tomllib.load(fh)
            apps.append(data)
    apps.sort(key=lambda a: a["id"])
    return apps


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=OUT_DEFAULT,
        help="Output catalog JSON path",
    )
    args = parser.parse_args()

    apps = load_apps()
    if not apps:
        print("error: no apps to publish", file=sys.stderr)
        return 1

    popularity_path = ROOT / "metadata" / "popularity.json"
    popularity = json.loads(popularity_path.read_text(encoding="utf-8")) if popularity_path.exists() else {}
    for app in apps:
        for key in ("stars", "installs"):
            value = popularity.get(app["id"], {}).get(key)
            if value is not None:
                app[key] = value
    profiles = tomllib.loads((ROOT / "metadata" / "profiles.toml").read_text(encoding="utf-8")).get("profiles", [])

    catalog = {
        "schema_version": 1,
        "generated_at": datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z"),
        "apps": apps,
        "profiles": profiles,
    }
    sha = git_sha()
    if sha:
        catalog["git_sha"] = sha

    out = args.output if args.output.is_absolute() else ROOT / args.output
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(
        json.dumps(catalog, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    try:
        rel = out.resolve().relative_to(ROOT)
    except ValueError:
        rel = out
    print(f"wrote {rel} ({len(apps)} apps)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
