#!/usr/bin/env python3
"""Validate all SVG assets in assets/ for XML well-formedness and responsive attributes."""

import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"


def main() -> int:
    svgs = sorted(ASSETS_DIR.rglob("*.svg"))
    if not svgs:
        print("[FAIL] No SVG files found in assets/")
        return 1

    errors = 0
    for svg in svgs:
        try:
            tree = ET.parse(svg)
            root = tree.getroot()
            if "viewBox" not in root.attrib:
                print(f"[FAIL] {svg.relative_to(ROOT)}: missing viewBox")
                errors += 1
            elif root.attrib.get("width") == "100%" and "height" in root.attrib:
                print(f"[FAIL] {svg.relative_to(ROOT)}: fixed height with width=100% causes mobile distortion")
                errors += 1
            else:
                print(f"[OK] {svg.relative_to(ROOT)}")
        except ET.ParseError as exc:
            print(f"[FAIL] {svg.relative_to(ROOT)}: {exc}")
            errors += 1

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
