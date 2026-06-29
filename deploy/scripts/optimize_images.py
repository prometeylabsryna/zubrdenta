#!/usr/bin/env python3
"""Стиснення PNG/JPG та генерація WebP для статичних зображень сайту."""

from __future__ import annotations

from pathlib import Path

from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parents[2]
IMAGES_ROOT = PROJECT_ROOT / 'newdesign' / 'assets' / 'images'

MAX_WIDTHS: dict[str, int] = {
    'mascots/zubr-point-right.png': 440,
    'mascots/zubr-point-left.png': 440,
    'mascots/zubr-standing.png': 360,
    'mascots/zubr-thumbs-up.png': 260,
    'mascots/zubr-braces-closeup.png': 400,
    'mascots/zubr-braces-thumbs-up.png': 400,
    'mascots/zubr-braces-point-right.png': 400,
    '677da6088532759dfbd940ee_optimized_1087.png': 1087,
    'about-clinic.jpg': 800,
    'about-team.jpg': 800,
    'breketi-page-hero.jpg': 1400,
}


def optimize_file(path: Path, max_width: int) -> tuple[int, int]:
    before = path.stat().st_size
    with Image.open(path) as img:
        img = img.convert('RGBA') if path.suffix.lower() == '.png' else img.convert('RGB')
        if img.width > max_width:
            ratio = max_width / img.width
            size = (max_width, max(1, round(img.height * ratio)))
            img = img.resize(size, Image.Resampling.LANCZOS)

        if path.suffix.lower() == '.png':
            img.save(path, 'PNG', optimize=True, compress_level=9)
        else:
            img.save(path, 'JPEG', optimize=True, quality=82, progressive=True)

        webp_path = path.with_suffix('.webp')
        img.save(webp_path, 'WEBP', quality=82, method=6)

    after = path.stat().st_size
    webp_size = webp_path.stat().st_size
    return before, after, webp_size


def main() -> None:
    total_before = 0
    total_after = 0
    total_webp = 0

    for rel_path, max_width in MAX_WIDTHS.items():
        path = IMAGES_ROOT / rel_path
        if not path.exists():
            print(f'SKIP missing: {rel_path}')
            continue
        before, after, webp_size = optimize_file(path, max_width)
        total_before += before
        total_after += after
        total_webp += webp_size
        print(
            f'OK {rel_path}: {before // 1024}KiB -> PNG {after // 1024}KiB, '
            f'WebP {webp_size // 1024}KiB'
        )

    print(
        f'Done. PNG {total_before // 1024}KiB -> {total_after // 1024}KiB, '
        f'WebP total {total_webp // 1024}KiB'
    )


if __name__ == '__main__':
    main()
