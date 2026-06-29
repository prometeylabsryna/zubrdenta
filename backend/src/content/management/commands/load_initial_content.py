from django.core.management.base import BaseCommand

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
from src.core.models import SiteSettings


class Command(BaseCommand):
    help = 'Заповнює БД початковим контентом з карти сайту'

    def handle(self, *args, **options):
        SiteSettings.load()
        HeroSection.load()
        AboutSection.load()
        BracesTeaser.load()
        BreketiPage.load()
        ServicesSection.load()
        ContactsSection.load()
        SiteImage.ensure_defaults()
        self.stdout.write('SiteSettings: OK')

        pillars = [
            {
                'title': 'Індивідуальний підхід',
                'text': 'Розробляємо плани лікування з урахуванням ваших потреб та побажань.',
                'icon': 'user',
                'order': 1,
            },
            {
                'title': 'Комфорт та турбота',
                'text': 'Забезпечуємо затишну атмосферу і уважне ставлення до кожного пацієнта.',
                'icon': 'heart',
                'order': 2,
            },
        ]
        for item in pillars:
            AboutPillar.objects.get_or_create(title=item['title'], defaults=item)

        services = [
            {'title': 'Ортодонтія', 'icon': 'layers', 'order': 1},
            {'title': 'Терапевтична стоматологія', 'icon': 'pulse', 'order': 2},
            {'title': 'Ортопедична стоматологія', 'icon': 'grid', 'order': 3},
            {'title': 'Хірургічна стоматологія', 'icon': 'wrench', 'order': 4},
            {'title': 'Дитяча стоматологія', 'icon': 'kids', 'order': 5, 'is_kids': True},
        ]
        for item in services:
            Service.objects.get_or_create(title=item['title'], defaults=item)

        material_group, _ = BracketGroup.objects.get_or_create(
            group_type=BracketGroup.GroupType.MATERIAL,
            defaults={
                'title': 'За матеріалом',
                'lead': 'Три типи брекетів — різна естетика, надійність і вартість',
                'order': 1,
            },
        )
        fixation_group, _ = BracketGroup.objects.get_or_create(
            group_type=BracketGroup.GroupType.FIXATION,
            defaults={
                'title': 'За кріпленням',
                'lead': 'Лігуючі або самолігуючі — залежно від ваших потреб і стилю життя',
                'order': 2,
            },
        )

        bracket_types = [
            {
                'group': material_group,
                'title': 'Металеві брекети',
                'slug': 'metalevi-brekety',
                'description': (
                    'Виготовляються з медичної сталі. Найпоширеніші та найнадійніші. '
                    'Вони добре тримаються на зубах пацієнта, добре очищаються, зручні, '
                    'так як мають невелику товщину, а також доступні за ціною.'
                ),
                'order': 1,
            },
            {
                'group': material_group,
                'title': 'Керамічні брекети',
                'slug': 'keramichni-brekety',
                'description': (
                    'Ці ортодонтичні конструкції виготовлені з кераміки. Вони виглядають '
                    'більш естетично, оскільки менше помітні на зубах. Їхній колір максимально '
                    'наближений до кольору зубів. Проте такі системи дорожчі, ніж металеві, '
                    'проте така брекет-система займає більше часу лікування.'
                ),
                'order': 2,
            },
            {
                'group': material_group,
                'title': 'Сапфірові брекети',
                'slug': 'safirovi-brekety',
                'description': (
                    'Виготовлені з штучно вирощених кристалів сапфіра. Ідеальний вибір для тих, '
                    'кому дуже важливим є зовнішній вигляд. Вони практично непомітні для '
                    'оточуючих, не фарбуються під час носіння та залишаються повністю прозорими. '
                    'Крім цього, на них не накопичується наліт, вони гіпоалергенні, довговічні '
                    'та прості у догляді. Недоліками є їх висока вартість та триваліший термін лікування.'
                ),
                'order': 3,
            },
            {
                'group': fixation_group,
                'title': 'Лігуючі системи',
                'slug': 'liguyuchi-systemy',
                'description': (
                    'Конструкція таких систем вбачає наявність лігатур. Лігатури (резиночки) '
                    'надійно тримають дугу в пазах брекетів. Лігатурні системи можуть мати '
                    'оригінальний вигляд за рахунок застосування лігатур різних кольорів, що є '
                    'додатковим стимулом для дітей та підлітків до лікування. Такі ортодонтичні '
                    'конструкції передбачають відвідування ортодонта кожного місяця для заміни лігатур.'
                ),
                'order': 1,
            },
            {
                'group': fixation_group,
                'title': 'Самолігуючі системи',
                'slug': 'samoliguyuchi-systemy',
                'description': (
                    'Більш сучасні системи, в яких дуга кріпиться до брекета за допомогою '
                    'спеціального замка. Такі ортодонтичні конструкції виглядають акуратніше та '
                    'естетичніше. З такими брекет-системами відвідувати лікаря для корекції потрібно '
                    'рідше – приблизно один раз на 2–3 місяці.'
                ),
                'order': 2,
            },
        ]
        for item in bracket_types:
            BracketType.objects.get_or_create(slug=item['slug'], defaults=item)

        self.stdout.write(self.style.SUCCESS('Початковий контент завантажено.'))
