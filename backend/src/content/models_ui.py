from django.db import models


class ServicesSection(models.Model):
    label = models.CharField('Мітка секції', max_length=60, default='Послуги')
    title = models.CharField('Заголовок', max_length=120, default='Стоматологічні послуги')
    subtitle = models.CharField(
        'Підзаголовок',
        max_length=255,
        default='Повний спектр стоматологічних послуг для всієї родини',
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Секція «Послуги»'
        verbose_name_plural = 'Секція «Послуги»'

    def __str__(self) -> str:
        return self.title

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls) -> 'ServicesSection':
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class ContactsSection(models.Model):
    label = models.CharField('Мітка секції', max_length=60, default='Контакти')
    title = models.CharField('Заголовок', max_length=120, default="Зв'яжіться з нами")
    phone_label = models.CharField('Підпис «Телефон»', max_length=40, default='Телефон')
    email_label = models.CharField('Підпис «Email»', max_length=40, default='Email')
    website_label = models.CharField('Підпис «Сайт»', max_length=40, default='Сайт')
    address_label = models.CharField('Підпис «Адреса»', max_length=40, default='Адреса')
    schedule_label = models.CharField('Підпис «Графік»', max_length=40, default='Графік роботи')
    call_button = models.CharField('Кнопка «Подзвонити»', max_length=40, default='Подзвонити')
    maps_button = models.CharField('Кнопка «Google Maps»', max_length=40, default='Google Maps')
    footer_contacts_label = models.CharField(
        'Підпис «Контакти» у футері',
        max_length=40,
        default='Контакти',
    )
    footer_nav_label = models.CharField(
        'Підпис «Навігація» у футері',
        max_length=40,
        default='Навігація',
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Секція «Контакти»'
        verbose_name_plural = 'Секція «Контакти»'

    def __str__(self) -> str:
        return self.title

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls) -> 'ContactsSection':
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj
