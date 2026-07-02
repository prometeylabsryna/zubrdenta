from django.apps import AppConfig


class ContentConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'src.content'
    verbose_name = 'Контент'

    def ready(self):
        from django.db.models.signals import post_delete, post_save

        from src.content.models import (
            AboutPillar,
            AboutSection,
            BracesTeaser,
            BracketGroup,
            BracketType,
            BreketiPage,
            ContactsSection,
            HeroSection,
            Service,
            ServicesSection,
        )
        from src.content.models_media import SiteImage
        from src.core.cache_utils import invalidate_site_cache

        cache_models = (
            SiteImage,
            HeroSection,
            AboutSection,
            AboutPillar,
            ServicesSection,
            Service,
            BracesTeaser,
            ContactsSection,
            BreketiPage,
            BracketGroup,
            BracketType,
        )

        for model in cache_models:
            post_save.connect(
                lambda **kwargs: invalidate_site_cache(),
                sender=model,
                dispatch_uid=f'zubroom_invalidate_site_cache_{model._meta.label_lower}_save',
            )
            post_delete.connect(
                lambda **kwargs: invalidate_site_cache(),
                sender=model,
                dispatch_uid=f'zubroom_invalidate_site_cache_{model._meta.label_lower}_delete',
            )
