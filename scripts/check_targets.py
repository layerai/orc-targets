"""Checks what the schema cannot: target ids are unique across files, and each
file lives under targets/<directory>/."""

import pathlib
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent / "targets"


def main() -> int:
    errors: list[str] = []
    seen: dict[str, pathlib.Path] = {}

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
