from django.core.cache import cache

SITE_CACHE_TTL = 300
_CACHE_PREFIX = 'zubroom:'


def cache_get_or_set(key: str, factory, timeout: int = SITE_CACHE_TTL):
    full_key = _CACHE_PREFIX + key
    value = cache.get(full_key)
    if value is None:
        value = factory()
        cache.set(full_key, value, timeout)
    return value


def invalidate_site_cache() -> None:
    cache.delete_many(
        [
            f'{_CACHE_PREFIX}settings',
            f'{_CACHE_PREFIX}site_images',
            f'{_CACHE_PREFIX}services_section',
            f'{_CACHE_PREFIX}contacts_section',
            f'{_CACHE_PREFIX}hero',
            f'{_CACHE_PREFIX}about',
            f'{_CACHE_PREFIX}braces_teaser',
            f'{_CACHE_PREFIX}breketi_page',
        ]
    )
