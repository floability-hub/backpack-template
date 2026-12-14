#!/usr/bin/env python3
"""Lint a backpack directory: layout, YAML syntax and, for submissions, backpack.yml.

Usage: validate_backpack.py [backpack_dir] [--submission [--json]]
  --submission  also require backpack.yml and its fields (template repo PRs only)
  --json        print validated submission metadata instead of just its name
Exits 1 on errors. Without --submission, prints an empty line on success.
"""
import json
import re
import sys
from pathlib import Path

import yaml

REQUIRED = [
    "workflow",
    "software/environment.yml",
]
OPTIONAL_YAML = ["data/data.yml", "compute/compute.yml"]

BACKPACK_MANIFEST = "backpack.yml"
BACKPACK_KEYS = ["name", "description", "license", "entrypoint"]
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,60}$")
GITHUB_USERNAME_RE = re.compile(r"[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    submission = "--submission" in sys.argv
    root = Path(args[0] if args else ".")
    errors = []

    required = REQUIRED + ([BACKPACK_MANIFEST] if submission else [])
    for rel in required:
        if not (root / rel).exists():
            errors.append(f"missing {rel}")

    yamls = {}
    for rel in [BACKPACK_MANIFEST, "software/environment.yml"] + OPTIONAL_YAML:
        f = root / rel
        if f.exists():
            try:
                yamls[rel] = yaml.safe_load(f.read_text()) or {}
            except yaml.YAMLError as e:
                errors.append(f"{rel} is not valid YAML: {e}")

    env = yamls.get("software/environment.yml", {})
    if isinstance(env, dict) and not env.get("dependencies"):
        errors.append("software/environment.yml: no dependencies listed")

    name = ""
    if submission:
        manifest = yamls.get(BACKPACK_MANIFEST, {})
        if not isinstance(manifest, dict):
            errors.append(f"{BACKPACK_MANIFEST} must be a mapping")
            manifest = {}
        for key in BACKPACK_KEYS:
            if not manifest.get(key):
                errors.append(f"{BACKPACK_MANIFEST}: missing '{key}'")

        name = str(manifest.get("name", ""))
        if name and not NAME_RE.match(name):
            errors.append(f"{BACKPACK_MANIFEST}: name '{name}' must use lowercase letters, digits and dashes")

        entry = manifest.get("entrypoint")
        if entry and not (root / "workflow" / str(entry)).exists():
            errors.append(f"{BACKPACK_MANIFEST}: entrypoint '{entry}' not found in workflow/")

        maintainers = manifest.get("maintainers", [])
        if not isinstance(maintainers, list):
            errors.append(f"{BACKPACK_MANIFEST}: maintainers must be a list of GitHub usernames")
        else:
            for index, username in enumerate(maintainers, start=1):
                if (
                    not isinstance(username, str)
                    or len(username) > 39
                    or not GITHUB_USERNAME_RE.fullmatch(username)
                ):
                    errors.append(f"{BACKPACK_MANIFEST}: maintainer #{index} must be a GitHub username")

    if errors:
        for e in errors:
            print(f"::error::{e}", file=sys.stderr)
        sys.exit(1)

    if submission and "--json" in sys.argv:
        print(json.dumps({
            "name": name,
            "description": str(manifest["description"]),
            "maintainers": list(dict.fromkeys(username.lower() for username in maintainers)),
        }))
    else:
        print(name)


if __name__ == "__main__":
    main()
