#!/usr/bin/env python3
"""Convert JPEG/PNG images to WebP at quality 85, preserving dimensions."""
from __future__ import annotations

import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("Pillow required. Run: python3 -m venv .venv && .venv/bin/pip install Pillow")
    sys.exit(1)

QUALITY = 85
ROOT = Path(__file__).resolve().parent.parent
IMAGES = ROOT / "images"
EXTENSIONS = {".jpg", ".jpeg", ".png", ".JPG", ".JPEG", ".PNG"}


def convert_file(src: Path) -> bool:
    dest = src.with_suffix(".webp")
    if dest.exists():
        return False
    with Image.open(src) as img:
        if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
            img.save(dest, "WEBP", quality=QUALITY, method=6)
        else:
            img.convert("RGB").save(dest, "WEBP", quality=QUALITY, method=6)
    return True


def main() -> None:
    if not IMAGES.is_dir():
        print(f"Missing images directory: {IMAGES}")
        sys.exit(1)

    converted = 0
    for path in sorted(IMAGES.iterdir()):
        if path.suffix not in EXTENSIONS:
            continue
        if convert_file(path):
            converted += 1
            if converted % 25 == 0:
                print(f"  converted {converted}...")

    print(f"Converted {converted} images to WebP at quality {QUALITY}")


if __name__ == "__main__":
    main()
