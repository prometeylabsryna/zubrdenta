from django.db import models


MASCOT_KEYS = frozenset(
    {
        'about_mascot_side',
        'about_mascot_center',
        'services_mascot',
        'braces_teaser_mascot',
        'breketi_intro_mascot',
        'breketi_stage_mascot',
        'breketi_cta_mascot',
    }
)

MASCOT_ADMIN_ORDER = (
    'about_mascot_side',
    'about_mascot_center',
    'services_mascot',
    'braces_teaser_mascot',
    'breketi_intro_mascot',
    'breketi_stage_mascot',
    'breketi_cta_mascot',
)

MASCOT_PLACEMENT = {
    'about_mascot_side': {
        'short': 'Головна → «Про нас», ліворуч від тексту (компʼютер)',
        'detail': (
            'Секція «Про нас» на головній. Видно на екранах ширше 900 px — '
            'зубрик зліва біля абзаців. На телефоні та планшеті цей зубрик не показується.'
        ),
    },
    'about_mascot_center': {
        'short': 'Головна → «Про нас», над текстом (телефон і планшет)',
        'detail': (
            'Секція «Про нас» на головній. Видно на екранах до 900 px — '
            'стоячий зубрик над текстом. На компʼютері цей зубрик прихований.'
        ),
    },
    'services_mascot': {
        'short': 'Головна → «Послуги», поруч із заголовком',
        'detail': 'Секція «Послуги» на головній — зубрик біля заголовка блоку.',
    },
    'braces_teaser_mascot': {
        'short': 'Головна → блок «Брекети» (тизер)',
        'detail': 'Темний блок про брекети на головній — зубрик праворуч від тексту.',
    },
    'breketi_intro_mascot': {
        'short': 'Сторінка «Брекети» → вступний блок',
        'detail': 'Сторінка /breketi/ — зубрик у блоці «Що таке брекети?» / вступі.',
    },
    'breketi_stage_mascot': {
        'short': 'Сторінка «Брекети» → блок типів брекетів',
        'detail': 'Сторінка /breketi/ — зубрик біля переліку видів брекет-систем.',
    },
    'breketi_cta_mascot': {
        'short': 'Сторінка «Брекети» → нижній заклик (CTA)',
        'detail': 'Сторінка /breketi/ — зубрик у нижньому блоці «Записатися на консультацію».',
    },
}


class SiteImage(models.Model):
    class ImageKey(models.TextChoices):
        LOGO = 'logo', 'Логотип (шапка та футер)'
        OG_IMAGE = 'og_image', 'Зображення для соцмереж (Open Graph)'
        FAVICON_16 = 'favicon_16', 'Favicon 16×16'
        FAVICON_32 = 'favicon_32', 'Favicon 32×32'
        APPLE_TOUCH = 'apple_touch', 'Apple Touch Icon'
        ABOUT_MASCOT_SIDE = 'about_mascot_side', '«Про нас» — ліворуч від тексту (компʼютер)'
        ABOUT_MASCOT_CENTER = 'about_mascot_center', '«Про нас» — над текстом (телефон, планшет)'
        SERVICES_MASCOT = 'services_mascot', '«Послуги» — біля заголовка (головна)'
        BRACES_TEASER_MASCOT = 'braces_teaser_mascot', '«Брекети» — тизер на головній'
        BREKETI_HERO = 'breketi_hero', 'Hero-фото сторінки брекетів'
        BREKETI_INTRO_MASCOT = 'breketi_intro_mascot', '«Брекети» — вступний блок'
        BREKETI_STAGE_MASCOT = 'breketi_stage_mascot', '«Брекети» — блок типів систем'
        BREKETI_CTA_MASCOT = 'breketi_cta_mascot', '«Брекети» — нижній заклик (CTA)'
        FOOTER_WAVES = 'footer_waves', 'Хвилі у футері'

    key = models.CharField('Ключ', max_length=40, choices=ImageKey.choices, unique=True)
    image = models.ImageField('Завантажене фото', upload_to='site/', blank=True)
    static_path = models.CharField(
        'Статичний шлях (fallback)',
        max_length=255,
        help_text='Використовується, якщо нове фото не завантажено.',
    )
    alt_text = models.CharField('Alt-текст', max_length=120, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['key']
        verbose_name = 'Зображення сайту'
        verbose_name_plural = 'Зображення сайту'

    def __str__(self) -> str:
        return self.get_key_display()

    @property
    def has_upload(self) -> bool:
        return bool(self.image)

    @property
    def is_mascot(self) -> bool:
        return self.key in MASCOT_KEYS

    @classmethod
    def load_dict(cls) -> dict[str, 'SiteImage']:
        return {item.key: item for item in cls.objects.all()}

    @classmethod
    def ensure_defaults(cls) -> None:
        defaults = {
            cls.ImageKey.LOGO: 'assets/images/zubroom-logo.svg',
            cls.ImageKey.OG_IMAGE: 'assets/images/677da6088532759dfbd940ee_optimized_1087.png',
            cls.ImageKey.FAVICON_16: 'assets/images/brand/favicon-16.png',
            cls.ImageKey.FAVICON_32: 'assets/images/brand/favicon-32.png',
            cls.ImageKey.APPLE_TOUCH: 'assets/images/brand/apple-touch-180.png',
            cls.ImageKey.ABOUT_MASCOT_SIDE: 'assets/images/mascots/zubr-point-right.png',
            cls.ImageKey.ABOUT_MASCOT_CENTER: 'assets/images/mascots/zubr-standing.png',
            cls.ImageKey.SERVICES_MASCOT: 'assets/images/mascots/zubr-thumbs-up.png',
            cls.ImageKey.BRACES_TEASER_MASCOT: 'assets/images/mascots/zubr-point-left.png',
            cls.ImageKey.BREKETI_HERO: 'assets/images/breketi-page-hero.jpg',
            cls.ImageKey.BREKETI_INTRO_MASCOT: 'assets/images/mascots/zubr-braces-closeup.png',
            cls.ImageKey.BREKETI_STAGE_MASCOT: 'assets/images/mascots/zubr-braces-thumbs-up.png',
            cls.ImageKey.BREKETI_CTA_MASCOT: 'assets/images/mascots/zubr-braces-thumbs-up.png',
            cls.ImageKey.FOOTER_WAVES: 'assets/images/brand/footer-waves.jpg',
        }
        for key, static_path in defaults.items():
            cls.objects.get_or_create(key=key, defaults={'static_path': static_path})


class MascotImageManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(key__in=MASCOT_KEYS)


class MascotImage(SiteImage):
    objects = MascotImageManager()

    class Meta:
        proxy = True
        verbose_name = 'Зубрик'
        verbose_name_plural = 'Зубрики'
