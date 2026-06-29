from django.templatetags.static import static
from django.utils.html import format_html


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
