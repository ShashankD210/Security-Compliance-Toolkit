#!/usr/bin/env python3
"""Fail CI if a workflow action is not pinned to a full commit SHA."""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github" / "workflows"
SHA = re.compile(r"^[0-9a-f]{40}$")
errors: list[str] = []


def inspect(value: object, source: Path) -> None:
    if isinstance(value, dict):
        for key, child in value.items():
            if key == "uses" and isinstance(child, str):
                if child.startswith("./"):
                    continue
                if "@" not in child:
                    errors.append(f"{source}: action reference has no ref: {child}")
                    continue
                ref = child.rsplit("@", 1)[1].split("#", 1)[0].strip()
                if not SHA.fullmatch(ref):
                    errors.append(f"{source}: action is not pinned to a 40-character SHA: {child}")
            inspect(child, source)
    elif isinstance(value, list):
        for child in value:
            inspect(child, source)


def main() -> int:
    for path in sorted(WORKFLOWS.glob("*.yml")):
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{path.relative_to(ROOT)}: YAML parse failed: {exc}")
            continue
        inspect(data, path.relative_to(ROOT))

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Verified full-SHA pins in {len(list(WORKFLOWS.glob('*.yml')))} workflow files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
