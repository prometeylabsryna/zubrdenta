#!/usr/bin/env python3
"""Process every image in subr/ -> transparent PNGs in subr_back/."""

from __future__ import annotations

import io
import re
from pathlib import Path

from PIL import Image, ImageOps
from rembg import remove

ROOT = Path(__file__).resolve().parents[1]
SUBR_DIR = ROOT / "subr"
OUT_DIR = ROOT / "subr_back"

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}
COPY_MARK = "копія"

# uuid fragment -> (width, height, flip_horizontal)
CANVAS_BY_UUID: dict[str, tuple[int, int, bool]] = {
    "086861c8-0313-45af-8007-3c20fd1f9b1a": (360, 616, False),
    "03257928-c659-48a2-bf00-beed1a0ae97f": (360, 616, False),
    "f3057990-fdf6-4051-a536-882d526d6139": (440, 674, False),
    "8b94fb5b-7251-4268-b615-81abca3e42bc": (440, 674, False),
    "2c4fad62-8e88-498b-9a08-2267a6024198": (440, 674, False),
    "82c07c6b-9b90-413b-8c34-d5ceb3b462da": (440, 674, True),
    "1e8c8ea5-768c-44a7-adab-9d47944081a5": (260, 424, False),
    "a77b80e4-4e8f-4bca-80a5-5d83af302eb9": (260, 424, False),
    "1677e9cb-2c18-4b28-8d9d-562ab3c9b005": (400, 470, False),
    "3952e268-68b5-4aa4-b822-a7b46b700ab8": (400, 555, False),
    "fec487bb-8873-467d-9de1-9da3eaea2178": (400, 648, False),
}

# primary source filename -> admin-ready name (non-copy files only)
ADMIN_NAMES: dict[str, str] = {
    "hf_20260629_100536_03257928-c659-48a2-bf00-beed1a0ae97f.png": "zubr-standing.png",
    "hf_20260629_100538_8b94fb5b-7251-4268-b615-81abca3e42bc.png": "zubr-point-right.png",
    "hf_20260629_100542_82c07c6b-9b90-413b-8c34-d5ceb3b462da.png": "zubr-point-left.png",
    "hf_20260629_100539_a77b80e4-4e8f-4bca-80a5-5d83af302eb9.png": "zubr-thumbs-up.png",
    "hf_20260622_114950_1677e9cb-2c18-4b28-8d9d-562ab3c9b005.png": "zubr-braces-closeup.png",
    "hf_20260623_091448_3952e268-68b5-4aa4-b822-a7b46b700ab8.png": "zubr-braces-thumbs-up.png",
    "hf_20260623_094718_fec487bb-8873-467d-9de1-9da3eaea2178.png": "zubr-braces-point-right.png",
}

UUID_RE = re.compile(
    r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
    re.IGNORECASE,
)


def list_sources() -> list[Path]:
    files = [p for p in SUBR_DIR.iterdir() if p.suffix.lower() in IMAGE_EXTS]
    return sorted(files, key=lambda p: p.name.lower())


def canvas_for_source(source: Path) -> tuple[int, int, bool]:
    match = UUID_RE.search(source.name)
    if not match:
        raise ValueError(f"Cannot detect mascot size for: {source.name}")
    uuid = match.group(0).lower()
    if uuid in CANVAS_BY_UUID:
        return CANVAS_BY_UUID[uuid]
    raise ValueError(f"No canvas mapping for uuid {uuid} in {source.name}")


def output_names(source: Path) -> list[str]:
    names = [f"{source.stem}.png"]
    if COPY_MARK not in source.name and source.name in ADMIN_NAMES:
        names.append(ADMIN_NAMES[source.name])
    return names


def trim_transparent(img: Image.Image) -> Image.Image:
    rgba = img.convert("RGBA")
    bbox = rgba.getbbox()
    if bbox:
        return rgba.crop(bbox)
    return rgba


def fit_to_canvas(img: Image.Image, width: int, height: int) -> Image.Image:
    scale = min(width / img.width, height / img.height)
    if scale < 1:
        new_size = (max(1, round(img.width * scale)), max(1, round(img.height * scale)))
        img = img.resize(new_size, Image.Resampling.LANCZOS)

    canvas = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    offset = ((width - img.width) // 2, (height - img.height) // 2)
    canvas.paste(img, offset, img)
    return canvas


def save_png(img: Image.Image, dest: Path) -> None:
    img.save(dest, format="PNG", optimize=True, compress_level=9)


def process_source(source: Path) -> None:
    width, height, flip_h = canvas_for_source(source)

    with source.open("rb") as handle:
        raw = handle.read()

    result = remove(raw)
    img = Image.open(io.BytesIO(result)).convert("RGBA")
    img = trim_transparent(img)
    if flip_h:
        img = ImageOps.mirror(img)
    img = fit_to_canvas(img, width, height)

    for name in output_names(source):
        save_png(img, OUT_DIR / name)

    flip_note = " flip" if flip_h else ""
    extra = ""
    names = output_names(source)
    if len(names) > 1:
        extra = f" + {names[1]}"
    print(f"OK  {names[0]}{extra}  {width}x{height}{flip_note}  <-  {source.name}")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    sources = list_sources()
    if not sources:
        raise SystemExit(f"No images found in {SUBR_DIR}")

    for source in sources:
        process_source(source)

    out_count = len(list(OUT_DIR.glob("*.png")))
    print(f"\nDone: {len(sources)} sources -> {out_count} PNG in {OUT_DIR}")


if __name__ == "__main__":
    main()
