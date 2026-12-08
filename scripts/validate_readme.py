#!/usr/bin/env python3
"""Validate README.md for required sections, local asset paths, and GitHub safety."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"

REQUIRED_SECTIONS = [
    "01 // ABOUT ME",
    "02 // DEVELOPER STATUS",
    "03 // TECH STACK",
    "04 // AREAS OF INTEREST",
    "05 // PROJECT SHOWCASE",
    "06 // GITHUB ANALYTICS & TELEMETRY",
    "07 // CONNECT WITH ME",
]


def main() -> int:
    text = README.read_text(encoding="utf-8")
    errors = 0

    for sec in REQUIRED_SECTIONS:
        if sec not in text:
            print(f"[FAIL] Missing section: {sec}")
            errors += 1

    if "<script" in text.lower():
        print("[FAIL] Disallowed <script> tag found in README.md")
        errors += 1

    local_imgs = re.findall(r'src="(\./[^"]+)"', text)
    for rel_path in local_imgs:
        clean_path = rel_path.split("?", 1)[0]
        target = ROOT / clean_path.lstrip("./")
        if not target.exists():
            print(f"[FAIL] Missing local asset referenced in README.md: {rel_path}")
            errors += 1
        else:
            print(f"[OK] Verified local asset: {rel_path}")

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
