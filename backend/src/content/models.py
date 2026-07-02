from django.db import models
from django.urls import reverse


class HeroSection(models.Model):
    badge = models.CharField('Бейдж', max_length=120, default='ЗубRoom · Луцьк')
    title_prefix = models.CharField('Заголовок (початок)', max_length=120, default='Ваш шлях до')
    title_highlight = models.CharField('Акцент у заголовку', max_length=80, default='ідеальної посмішки')
    title_suffix = models.CharField('Заголовок (кінець)', max_length=120, default='починається тут')
    text = models.CharField(
        'Підзаголовок',
        max_length=255,
        default="Лікування, профілактика, естетика — усе для здоров'я ваших зубів.",
    )
    cta_primary = models.CharField('CTA основна', max_length=80, default='Записатися на прийом')
    cta_secondary = models.CharField('CTA додаткова', max_length=80, default='Наші послуги')
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Герой (головна)'
        verbose_name_plural = 'Герой (головна)'

    def __str__(self) -> str:
        return f'{self.title_prefix} {self.title_highlight} {self.title_suffix}'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls) -> 'HeroSection':
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class AboutSection(models.Model):
    ABOUT_IMAGE_WIDTH = 800
    ABOUT_IMAGE_HEIGHT = 1000
    ABOUT_IMAGE_MIN_WIDTH = 600
    ABOUT_IMAGE_MIN_HEIGHT = 750
    ABOUT_IMAGE_ASPECT = 3 / 4
    ABOUT_IMAGE_ASPECT_TOLERANCE = 0.12

    label = models.CharField('Мітка', max_length=60, default='Про нас')
    title = models.CharField('Заголовок', max_length=120, default='ЗубRoom')
    paragraph_1 = models.TextField(
        default=(
            "Наша стоматологічна клініка — це місце, де ми піклуємося про ваше здоров'я "
            'і комфорт. Ми використовуємо сучасні технології, дотримуємося високих '
            'стандартів лікування та постійно вдосконалюємо наші підходи.'
        ),
    )
    paragraph_2 = models.TextField(
        default=(
            'У нашій команді працюють досвідчені спеціалісти, які з турботою та '
            'індивідуальним підходом допоможуть вам досягти ідеальної усмішки. Клініка '
            'оснащена новітнім обладнанням, яке дозволяє проводити точну діагностику, '
            'безболісне лікування та створювати протези найвищої якості.'
        ),
    )
    image = models.ImageField(
        'Фото брекетів',
        upload_to='about/',
        blank=True,
        help_text='JPG або PNG, рекомендовано 800 × 1000 px (3∶4).',
    )
    image_static = models.CharField(
        'Статичне фото (шлях)',
        max_length=255,
        default='assets/images/6782840094a94c35a8492428_optimized_1346.jpg',
    )
    cta_text = models.CharField('CTA', max_length=80, default="Зв'язатися з нами")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Секція «Про нас»'
        verbose_name_plural = 'Секція «Про нас»'

    def __str__(self) -> str:
        return self.title

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls) -> 'AboutSection':
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    @property
    def image_url(self) -> str:
        if self.image:
            return self.image.url
        return self.image_static


class AboutPillar(models.Model):
    title = models.CharField('Заголовок', max_length=120)
    text = models.TextField('Текст')
    icon = models.CharField(
        'Іконка',
        max_length=32,
        choices=[
            ('user', 'Користувач'),
            ('heart', 'Серце'),
        ],
        default='user',
    )
    order = models.PositiveSmallIntegerField('Порядок', default=0)
    is_active = models.BooleanField('Активний', default=True)

    class Meta:
        ordering = ['order', 'pk']
        verbose_name = 'Перевага (Про нас)'
        verbose_name_plural = 'Переваги (Про нас)'

    def __str__(self) -> str:
        return self.title


class Service(models.Model):
    ICON_CHOICES = [
        ('layers', 'Шари'),
        ('pulse', 'Пульс'),
        ('grid', 'Сітка'),
        ('wrench', 'Інструмент'),
        ('kids', 'Дитяча'),
    ]

    title = models.CharField('Назва', max_length=120)
    icon = models.CharField('Іконка', max_length=20, choices=ICON_CHOICES, default='layers')
    order = models.PositiveSmallIntegerField('Порядок', default=0)
    is_active = models.BooleanField('Активний', default=True)
    is_kids = models.BooleanField('Дитяча стоматологія', default=False)

    class Meta:
        ordering = ['order', 'pk']
        verbose_name = 'Послуга'
        verbose_name_plural = 'Послуги'

    def __str__(self) -> str:
        return self.title


class BracesTeaser(models.Model):
    label = models.CharField('Мітка', max_length=60, default='Ортодонтія')
    title = models.CharField(
        'Заголовок',
        max_length=255,
        default='Брекет-системи для ідеальної посмішки',
    )
    text = models.TextField(
        default=(
            'Металеві, керамічні та сапфірові брекети — лігуючі та самолігуючі системи. '
            'Підберемо оптимальний варіант саме для вас.'
        ),
    )
    cta_primary = models.CharField('CTA основна', max_length=80, default='Детальніше про брекети')
    cta_secondary = models.CharField('CTA додаткова', max_length=80, default='Записатися')
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Тизер брекетів'
        verbose_name_plural = 'Тизер брекетів'

    def __str__(self) -> str:
        return self.title

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls) -> 'BracesTeaser':
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class BreketiPage(models.Model):
    hero_label = models.CharField('Мітка hero', max_length=60, default='Ортодонтія')
    hero_title = models.CharField('Заголовок hero', max_length=120, default='Про брекет-системи')
    hero_text = models.TextField(
        default=(
            'Брекети — це спеціальна система для вирівнювання зубів та виправлення прикусу. '
            'Оберіть тип системи, який найкраще підходить саме вам.'
        ),
    )
    intro_text = models.TextField(
        default=(
            'Допоможемо обрати брекет-систему, яка підійде саме вам — від надійних металевих '
            'до майже непомітних сапфірових'
        ),
    )
    cta_title = models.CharField(
        'CTA заголовок',
        max_length=120,
        default='Готові до ідеальної посмішки?',
    )
    cta_text = models.TextField(
        default=(
            'Запишіться на консультацію — наш ортодонт підбере брекет-систему, '
            'яка найкраще підійде саме вам.'
        ),
    )
    cta_label = models.CharField('Мітка CTA', max_length=60, default='Запис')
    cta_call_button = models.CharField('Кнопка «Подзвонити»', max_length=40, default='Подзвонити')
    cta_contacts_button = models.CharField('Кнопка «Контакти»', max_length=40, default='Контакти')
    meta_description = models.TextField(
        default=(
            'Брекет-системи в ЗубRoom, Луцьк: металеві, керамічні, сапфірові '
            'брекети, лігуючі та самолігуючі системи.'
        ),
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Сторінка брекетів'
        verbose_name_plural = 'Сторінка брекетів'

    def __str__(self) -> str:
        return 'Брекет-система'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls) -> 'BreketiPage':
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    def get_absolute_url(self) -> str:
        return reverse('content:breketi')


class BracketGroup(models.Model):
    class GroupType(models.TextChoices):
        MATERIAL = 'material', 'За матеріалом'
        FIXATION = 'fixation', 'За кріпленням'

    group_type = models.CharField('Тип', max_length=20, choices=GroupType.choices, unique=True)
    title = models.CharField('Заголовок', max_length=120)
    lead = models.CharField('Підзаголовок', max_length=255)
    order = models.PositiveSmallIntegerField('Порядок', default=0)

    class Meta:
        ordering = ['order', 'pk']
        verbose_name = 'Група брекетів'
        verbose_name_plural = 'Групи брекетів'

    def __str__(self) -> str:
        return self.title


class BracketType(models.Model):
    group = models.ForeignKey(
        BracketGroup,
        on_delete=models.CASCADE,
        related_name='types',
        verbose_name='Група',
    )
    title = models.CharField('Назва', max_length=120)
    slug = models.SlugField('Slug', max_length=80, unique=True)
    description = models.TextField('Опис')
    order = models.PositiveSmallIntegerField('Порядок', default=0)
    is_active = models.BooleanField('Активний', default=True)

    class Meta:
        ordering = ['order', 'pk']
        verbose_name = 'Тип брекетів'
        verbose_name_plural = 'Типи брекетів'

    def __str__(self) -> str:
        return self.title


from .models_media import MascotImage, SiteImage  # noqa: E402, F401
from .models_ui import ContactsSection, ServicesSection  # noqa: E402, F401
