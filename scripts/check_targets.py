"""Checks what the schema cannot: target ids are unique across files, each
file lives under targets/<directory>/, and every file there is a visible .yaml
spec (the schema check's glob skips anything else)."""

import pathlib
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent / "targets"


def main() -> int:
    errors: list[str] = []
    seen: dict[str, pathlib.Path] = {}

    for path in sorted(p for p in ROOT.rglob("*") if p.is_file()):
        rel = path.relative_to(ROOT.parent)

        if path.suffix != ".yaml":
            errors.append(f"{rel}: only .yaml files belong under targets/")
        elif any(part.startswith(".") for part in path.relative_to(ROOT).parts):
            errors.append(f"{rel}: hidden files and directories are not allowed under targets/")

    files = sorted(ROOT.rglob("*.yaml"))
    if not files:
        errors.append("no target specs found under targets/")

    for path in files:
        rel = path.relative_to(ROOT.parent)

        if len(path.relative_to(ROOT).parts) != 2:
            errors.append(f"{rel}: specs live one level down, in targets/<network>/<placement>.yaml")

        spec = yaml.safe_load(path.read_text())
        target_id = spec.get("id") if isinstance(spec, dict) else None

        if target_id in seen:
            errors.append(f"{rel}: id {target_id!r} is already used by {seen[target_id]}")
        elif target_id:
            seen[target_id] = rel

    for error in errors:
        print(f"::error::{error}")

    print(f"{len(files)} specs, {len(seen)} unique ids")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
