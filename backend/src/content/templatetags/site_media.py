from pathlib import Path

from django import template
from django.conf import settings
from django.templatetags.static import static

register = template.Library()

WEBP_SUFFIX = '.webp'
STATIC_IMAGE_ROOT = settings.BASE_DIR.parent / 'newdesign' / 'assets' / 'images'
STATIC_IMAGE_PREFIX = 'assets/images/'


def _local_static_image_path(static_path: str) -> Path:
    if static_path.startswith(STATIC_IMAGE_PREFIX):
        return STATIC_IMAGE_ROOT / static_path[len(STATIC_IMAGE_PREFIX):]
    return STATIC_IMAGE_ROOT / static_path


def _webp_static_path(static_path: str) -> str | None:
    if not static_path:
        return None
    webp_static = str(Path(static_path).with_suffix(WEBP_SUFFIX)).replace('\\', '/')
    if _local_static_image_path(static_path).with_suffix(WEBP_SUFFIX).exists():
        return webp_static
    return None


@register.simple_tag
def site_image_url(site_images, key):
    """Повертає URL завантаженого або статичного зображення."""
    image = site_images.get(key)
    if not image:
        return ''
    if image.has_upload:
        return image.image.url
    return static(image.static_path)


@register.simple_tag
def site_image_sources(site_images, key):
    """Повертає fallback та WebP URL для статичних зображень."""
    image = site_images.get(key)
    if not image:
        return {'fallback': '', 'webp': ''}

    if image.has_upload:
        return {'fallback': image.image.url, 'webp': ''}

    fallback = static(image.static_path)
    webp_path = _webp_static_path(image.static_path)
    webp = static(webp_path) if webp_path else ''
    return {'fallback': fallback, 'webp': webp}
