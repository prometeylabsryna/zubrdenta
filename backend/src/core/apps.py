from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'src.core'
    verbose_name = 'Ядро'

    def ready(self):
        from django.db.models.signals import post_delete, post_save

        from src.core.cache_utils import invalidate_site_cache
        from src.core.models import SiteSettings

        post_save.connect(
            lambda **kwargs: invalidate_site_cache(),
            sender=SiteSettings,
            dispatch_uid='zubroom_invalidate_site_cache_settings',
        )
        post_delete.connect(
            lambda **kwargs: invalidate_site_cache(),
            sender=SiteSettings,
            dispatch_uid='zubroom_invalidate_site_cache_settings_delete',
        )
