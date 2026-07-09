import re

from django.core.exceptions import ValidationError
from django.db import models

GTM_CONTAINER_ID_RE = re.compile(r'^GTM-[A-Z0-9]+$', re.IGNORECASE)

DEFAULT_MAPS_URL = (
    'https://www.google.com/maps/place/'
    '%D0%A1%D1%82%D0%BE%D0%BC%D0%B0%D1%82%D0%BE%D0%BB%D0%BE%D0%B3%D1%96%D1%8F+'
    '%D0%9E%D0%BD%D1%96%D1%89%D1%83%D0%BA%D0%B0/@50.7633323,25.3589609,17z/'
    'data=!3m1!4b1!4m6!3m5!1s0x4725976cb6a676bb%3A0x6c353a802a4bc9cc!'
    '8m2!3d50.7633323!4d25.3589609!16s%2Fg%2F11fn58f49q'
)
DEFAULT_MAPS_EMBED_URL = (
    'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d2523.660296093313!'
    '!2d25.3589609!3d50.7633323!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!'
    '!1s0x4725976cb6a676bb%3A0x6c353a802a4bc9cc!2z0KHRgtC-0LzQsNGC0L7Qu9C-0LPRltGPINCe0L3RltGJ0YPQutCw'
    '!5e0!3m2!1suk!2sua!4v1736524965805!5m2!1suk!2sua'
)


class SiteSettings(models.Model):
    """Singleton — глобальні налаштування клініки."""

    site_name = models.CharField('Назва клініки', max_length=120, default='ЗубRoom')
    phone = models.CharField('Телефон', max_length=32, default='+38 (095) 529 7255')
    phone_raw = models.CharField('Телефон (href)', max_length=20, default='+380955297255')
    email = models.EmailField('Email', default='stom.onishchuk@gmail.com')
    address = models.CharField('Адреса', max_length=255, default='м. Луцьк, вул. Кравчука, 17')
    address_short = models.CharField(
        'Адреса (коротка)',
        max_length=255,
        default='вул. Кравчука, 17, м. Луцьк',
    )
    schedule = models.CharField('Графік', max_length=120, default='Пн – Пт: 08:00–22:00')
    instagram_url = models.URLField(
        'Instagram',
        default='https://www.instagram.com/stomatologiya_onishchuka',
    )
    telegram_url = models.URLField('Telegram', default='https://t.me/+380955297255')
    zubroom_url = models.URLField('Сайт ZubRoom', default='https://zubroom.com.ua')
    maps_url = models.URLField(
        'Google Maps',
        max_length=500,
        default=DEFAULT_MAPS_URL,
    )
    maps_embed_url = models.URLField(
        'Google Maps embed',
        max_length=500,
        default=DEFAULT_MAPS_EMBED_URL,
    )
    meta_description = models.TextField(
        'Meta description (головна)',
        default=(
            "Наша стоматологічна клініка — це місце, де ми піклуємося про ваше здоров'я "
            'і комфорт. Ми використовуємо сучасні технології, дотримуємося високих '
            'стандартів лікування та постійно вдосконалюємо наші підходи.'
        ),
    )
    nav_about = models.CharField('Меню «Про нас»', max_length=40, default='Про нас')
    nav_services = models.CharField('Меню «Послуги»', max_length=40, default='Послуги')
    nav_braces = models.CharField('Меню «Брекети»', max_length=40, default='Брекети')
    nav_contacts = models.CharField('Меню «Контакти»', max_length=40, default='Контакти')
    nav_braces_mobile = models.CharField(
        'Меню «Брекети» (мобільне)',
        max_length=60,
        default='Брекет-система',
    )
    header_cta = models.CharField('Кнопка «Записатися» (шапка)', max_length=40, default='Записатися')
    mobile_cta = models.CharField(
        'Кнопка «Записатися» (мобільне меню)',
        max_length=60,
        default='Записатися на прийом',
    )
    zubroom_link_text = models.CharField(
        'Текст посилання ZubRoom',
        max_length=60,
        default='zubroom.com.ua',
    )
    footer_copyright = models.CharField(
        'Копірайт у футері',
        max_length=120,
        default='ЗубRoom',
    )
    gtm_container_id = models.CharField(
        'Google Tag Manager ID',
        max_length=20,
        blank=True,
        default='GTM-KNWDCBTK',
        help_text='Наприклад GTM-KNWDCBTK. Залиште порожнім, щоб вимкнути GTM.',
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Налаштування сайту'
        verbose_name_plural = 'Налаштування сайту'

    def __str__(self) -> str:
        return self.site_name

    def clean(self) -> None:
        super().clean()
        gtm_id = (self.gtm_container_id or '').strip()
        if gtm_id and not GTM_CONTAINER_ID_RE.match(gtm_id):
            raise ValidationError(
                {
                    'gtm_container_id': (
                        'Невірний формат GTM Container ID (очікується GTM-XXXXXXX).'
                    ),
                },
            )
        self.gtm_container_id = gtm_id.upper() if gtm_id else ''

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls) -> 'SiteSettings':
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj
