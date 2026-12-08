#!/usr/bin/env python3
"""Validate all SVG assets in assets/ for XML well-formedness."""

import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"


def main() -> int:
    svgs = list(ASSETS_DIR.rglob("*.svg"))
    if not svgs:
        print("[FAIL] No SVG files found in assets/")
        return 1

    errors = 0
    for svg in svgs:
        try:
            ET.parse(svg)
            print(f"[OK] {svg.relative_to(ROOT)}")
        except ET.ParseError as exc:
            print(f"[FAIL] {svg.relative_to(ROOT)}: {exc}")
            errors += 1

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
