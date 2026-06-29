#!/usr/bin/env python3
"""Remove background from subr mascots and save optimized transparent PNGs."""

from __future__ import annotations

import io
from pathlib import Path

from PIL import Image
from rembg import remove

ROOT = Path(__file__).resolve().parents[1]
SUBR_DIR = ROOT / "subr"
OUT_DIR = ROOT / "newdesign" / "assets" / "images" / "mascots"

SOURCE_MAP = {
    "zubr-standing.png": "hf_20260617_094657_086861c8-0313-45af-8007-3c20fd1f9b1a.png",
    "zubr-thumbs-up.png": "hf_20260623_082700_1e8c8ea5-768c-44a7-adab-9d47944081a5.jpeg",
    "zubr-point-left.png": "hf_20260622_115320_2c4fad62-8e88-498b-9a08-2267a6024198.png",
    "zubr-point-right.png": "hf_20260622_115324_f3057990-fdf6-4051-a536-882d526d6139.png",
    "zubr-braces-closeup.png": "hf_20260622_114950_1677e9cb-2c18-4b28-8d9d-562ab3c9b005.png",
    "zubr-braces-point-right.png": "hf_20260623_094718_fec487bb-8873-467d-9de1-9da3eaea2178.png",
    "zubr-braces-thumbs-up.png": "hf_20260623_091448_3952e268-68b5-4aa4-b822-a7b46b700ab8.png",
}

MAX_WIDTH = 800


def trim_transparent(img: Image.Image) -> Image.Image:
    rgba = img.convert("RGBA")
    bbox = rgba.getbbox()
    if bbox:
        return rgba.crop(bbox)
    return rgba


def optimize_png(img: Image.Image, dest: Path) -> None:
    if img.width > MAX_WIDTH:
        ratio = MAX_WIDTH / img.width
        new_size = (MAX_WIDTH, max(1, round(img.height * ratio)))
        img = img.resize(new_size, Image.Resampling.LANCZOS)

    img.save(dest, format="PNG", optimize=True)


def process_one(source_name: str, dest_name: str) -> None:
    source = SUBR_DIR / source_name
    dest = OUT_DIR / dest_name

    if not source.exists():
        raise FileNotFoundError(source)

    with source.open("rb") as handle:
        raw = handle.read()

    result = remove(raw)
    img = Image.open(io.BytesIO(result)).convert("RGBA")
    img = trim_transparent(img)
    optimize_png(img, dest)
    print(f"OK  {dest_name}  ({img.width}x{img.height})")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for dest_name, source_name in SOURCE_MAP.items():
        process_one(source_name, dest_name)
    print(f"\nDone: {len(SOURCE_MAP)} mascots -> {OUT_DIR}")


if __name__ == "__main__":
    main()
