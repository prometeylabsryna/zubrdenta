from django.contrib import admin
from unfold.admin import ModelAdmin

from src.core.admin_utils import SingletonModelAdmin

from .models import SiteSettings


@admin.register(SiteSettings)
class SiteSettingsAdmin(SingletonModelAdmin):
    fieldsets = (
        (
            'Клініка',
            {
                'fields': (
                    'site_name',
                    'meta_description',
                ),
            },
        ),
        (
            'Контакти',
            {
                'fields': (
                    'phone',
                    'phone_raw',
                    'email',
                    'address',
                    'address_short',
                    'schedule',
                ),
            },
        ),
        (
            'Посилання',
            {
                'fields': (
                    'instagram_url',
                    'telegram_url',
                    'zubroom_url',
                    'zubroom_link_text',
                    'maps_url',
                    'maps_embed_url',
                ),
            },
        ),
        (
            'Меню та кнопки',
            {
                'fields': (
                    'nav_about',
                    'nav_services',
                    'nav_braces',
                    'nav_braces_mobile',
                    'nav_contacts',
                    'header_cta',
                    'mobile_cta',
                    'footer_copyright',
                ),
            },
        ),
        (
            'Аналітика',
            {
                'fields': ('gtm_container_id',),
                'description': (
                    'Google Tag Manager. Залиште поле порожнім, щоб не завантажувати теги на сайті.'
                ),
            },
        ),
    )
