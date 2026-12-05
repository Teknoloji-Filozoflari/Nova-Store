#!/usr/bin/env python3
"""Create a new app entry: apps/<category>/<id>.toml.

Asks a few questions (or takes them as flags), picks the trust class and
privilege that match the install method, writes the file and runs the
catalog validator on it.

Examples:
  python3 scripts/new_app.py                      # asks step by step
  python3 scripts/new_app.py --id mytool --name MyTool \\
      --description "Kısa Türkçe açıklama." --category development \\
      --source https://github.com/me/mytool --license MIT \\
      --executable mytool --method cargo --package mytool
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    import tomli as tomllib  # type: ignore

ROOT = Path(__file__).resolve().parents[1]
RISK = (
    "Registry install (cargo/npm/pypi/uv): package contents are not pinned by "
    "Nova-Store signatures; review upstream before install."
)
METHODS = {
    "pacman": (["sudo", "pacman", "-S", "--noconfirm"], "elevated", "A"),
    "apt": (["sudo", "apt", "install", "-y"], "elevated", "A"),
    "dnf": (["sudo", "dnf", "install", "-y"], "elevated", "A"),
    "brew": (["brew", "install"], "user", "A"),
    "cargo": (["cargo", "install"], "user", "C"),
    "pipx": (["pipx", "install"], "user", "C"),
    "uv": (["uv", "tool", "install"], "user", "C"),
    "npm": (["npm", "install", "-g"], "user", "C"),
    "manual": ([], "none", "D"),
}
NOTE_PREFIX = {
    "pacman": "sudo pacman -S",
    "apt": "sudo apt install",
    "dnf": "sudo dnf install",
    "brew": "brew install",
    "cargo": "cargo install",
    "pipx": "pipx install",
    "uv": "uv tool install",
    "npm": "npm install -g",
}


def categories() -> list[str]:
    data = tomllib.loads((ROOT / "metadata" / "categories.toml").read_text(encoding="utf-8"))
    return [c["id"] for c in data["categories"]]


def ask(label: str, default: str | None = None) -> str:
    suffix = f" [{default}]" if default else ""
    while True:
        value = input(f"{label}{suffix}: ").strip() or (default or "")
        if value:
            return value


def q(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def render(a: argparse.Namespace) -> str:
    prefix, privilege, trust = METHODS[a.method]
    lines = [
        f"id = {q(a.id)}",
        f"name = {q(a.name)}",
        f"description = {q(a.description)}",
        f"category = {q(a.category)}",
        f"source = {q(a.source)}",
        f"license = {q(a.license)}",
        f"executable = {q(a.executable)}",
        f"install_method = {q(a.method)}",
        'supported_platforms = ["linux-x64", "linux-aarch64"]',
        f"privilege = {q(privilege)}",
        f"trust_class = {q(trust)}",
    ]
    if trust == "C":
        lines.append(f'risk_note = """\n{RISK}\n"""')
    if a.method != "manual":
        argv = prefix + [a.package]
        lines.append("install_command = [" + ", ".join(q(x) for x in argv) + "]")
    notes = []
    if a.method != "manual":
        notes.append(f"{a.method}: {NOTE_PREFIX[a.method]} {a.package}")
    for extra in a.also or []:
        method, _, pkg = extra.partition("=")
        if method in NOTE_PREFIX and pkg:
            notes.append(f"{method}: {NOTE_PREFIX[method]} {pkg}")
        elif method == "nix" and pkg:
            notes.append(f"nix: nix profile install nixpkgs#{pkg}")
    notes.append(f"Resmî: {a.source}")
    lines.append('install_notes = """\n' + "\n".join(notes) + '\n"""')
    return "\n".join(lines) + "\n"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--id")
    p.add_argument("--name")
    p.add_argument("--description", help="one short Turkish sentence")
    p.add_argument("--category", choices=categories())
    p.add_argument("--source", help="https:// project page or repository")
    p.add_argument("--license", help="SPDX id, e.g. MIT, Apache-2.0, GPL-3.0-only")
    p.add_argument("--executable", help="command name that runs the tool")
    p.add_argument("--method", choices=sorted(METHODS))
    p.add_argument("--package", help="package name for the install method")
    p.add_argument(
        "--also",
        action="append",
        metavar="METHOD=PACKAGE",
        help="extra install option, e.g. --also brew=mytool --also nix=mytool",
    )
    p.add_argument("--force", action="store_true", help="overwrite an existing file")
    a = p.parse_args()

    a.id = a.id or ask("Kimlik (küçük harf, ör. mytool)")
    a.name = a.name or ask("Görünen ad", a.id)
    a.description = a.description or ask("Kısa Türkçe açıklama")
    a.category = a.category or ask(f"Kategori ({', '.join(categories())})", "daily")
    a.source = a.source or ask("Proje adresi (https://…)")
    a.license = a.license or ask("Lisans (SPDX)", "MIT")
    a.executable = a.executable or ask("Çalıştırılan komut", a.id)
    a.method = a.method or ask(f"Kurulum yöntemi ({', '.join(sorted(METHODS))})", "cargo")
    if a.method not in METHODS or a.category not in categories():
        print("error: unknown method or category", file=sys.stderr)
        return 2
    if a.method != "manual":
        a.package = a.package or ask("Paket adı", a.id)

    path = ROOT / "apps" / a.category / f"{a.id}.toml"
    if path.exists() and not a.force:
        print(f"error: {path.relative_to(ROOT)} already exists (use --force)", file=sys.stderr)
        return 1
    path.write_text(render(a), encoding="utf-8")
    print(f"wrote {path.relative_to(ROOT)}")
    return subprocess.call([sys.executable, str(ROOT / "scripts" / "validate_catalog.py")])


if __name__ == "__main__":
    sys.exit(main())
