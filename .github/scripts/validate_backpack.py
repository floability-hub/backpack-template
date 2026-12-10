#!/usr/bin/env python3
"""Lint a backpack directory: required files, hub.yml, YAML syntax.

Usage: validate_backpack.py [backpack_dir]
Exits 1 on errors. On success prints the hub.yml name to stdout.
"""
import re
import sys
from pathlib import Path

import yaml

REQUIRED = [
    "hub.yml",
    "workflow",
    "software/environment.yml",
    "data/data.yml",
    "compute/compute.yml",
]
HUB_KEYS = ["name", "description", "license", "entrypoint"]
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,60}$")


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    errors = []

    for rel in REQUIRED:
        if not (root / rel).exists():
            errors.append(f"missing {rel}")

    yamls = {}
    for rel in ["hub.yml", "software/environment.yml", "data/data.yml", "compute/compute.yml"]:
        f = root / rel
        if f.exists():
            try:
                yamls[rel] = yaml.safe_load(f.read_text()) or {}
            except yaml.YAMLError as e:
                errors.append(f"{rel} is not valid YAML: {e}")

    hub = yamls.get("hub.yml", {})
    if not isinstance(hub, dict):
        errors.append("hub.yml must be a mapping")
        hub = {}
    for key in HUB_KEYS:
        if not hub.get(key):
            errors.append(f"hub.yml: missing '{key}'")

    name = str(hub.get("name", ""))
    if name and not NAME_RE.match(name):
        errors.append(f"hub.yml: name '{name}' must use lowercase letters, digits and dashes")

    entry = hub.get("entrypoint")
    if entry and not (root / "workflow" / str(entry)).exists():
        errors.append(f"hub.yml: entrypoint '{entry}' not found in workflow/")

    env = yamls.get("software/environment.yml", {})
    if isinstance(env, dict) and not env.get("dependencies"):
        errors.append("software/environment.yml: no dependencies listed")

    if errors:
        for e in errors:
            print(f"::error::{e}")
        sys.exit(1)

    print(name)


if __name__ == "__main__":
    main()
