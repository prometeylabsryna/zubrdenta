from PIL import Image, UnidentifiedImageError

from django.templatetags.static import static
from django.utils.html import format_html


def admin_image_dimensions(image_field) -> tuple[int, int] | None:
    if not image_field:
        return None
    try:
        with Image.open(image_field) as img:
            return img.size
    except (UnidentifiedImageError, OSError, TypeError, ValueError):
        return None


def admin_about_image_requirements_html(
    width: int,
    height: int,
    *,
    min_width: int,
    min_height: int,
) -> str:
    return format_html(
        '<ul style="margin:0;padding-left:18px;color:#334155;line-height:1.6;">'
        '<li><strong>Рекомендований розмір:</strong> {} × {} px (співвідношення 3∶4)</li>'
        '<li><strong>Мінімум:</strong> {} × {} px</li>'
        '<li><strong>Формат:</strong> JPG або PNG</li>'
        '<li>На компʼютері блок 3∶4 (до 380 × 480 px на екрані).</li>'
        '<li>На планшеті (до 1024 px) — широкий кадр 16∶9, висота до 280 px.</li>'
        '<li>На телефоні (до 768 px) фото приховане.</li>'
        '<li>Зайве обрізається по центру — важливий обʼєкт тримайте в середині кадру.</li>'
        '</ul>',
        width,
        height,
        min_width,
        min_height,
    )


def admin_image_preview(image_field, max_height=120):
    if not image_field:
        return '—'
    return format_html(
        '<img src="{}" alt="" style="max-height:{}px;max-width:240px;border-radius:8px;object-fit:contain;" />',
        image_field.url,
        max_height,
    )


def admin_static_image_preview(static_path, max_height=120):
    if not static_path:
        return '—'
    return format_html(
        '<img src="{}" alt="" style="max-height:{}px;max-width:240px;border-radius:8px;object-fit:contain;" />',
        static(static_path),
        max_height,
    )


def admin_site_image_preview(site_image, max_height=120):
    if site_image.has_upload:
        return admin_image_preview(site_image.image, max_height=max_height)
    return admin_static_image_preview(site_image.static_path, max_height=max_height)
