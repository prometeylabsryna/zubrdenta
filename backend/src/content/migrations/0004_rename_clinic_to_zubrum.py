from django.db import migrations

REPLACEMENTS = [
    ('Стоматологія Оніщука · Луцьк', 'Зубрум · Луцьк'),
    ('Стоматологія Оніщука', 'Зубрум'),
    (
        'Брекет-системи в Стоматології Оніщука, Луцьк: металеві, керамічні, сапфірові '
        'брекети, лігуючі та самолігуючі системи.',
        'Брекет-системи в Зубрум, Луцьк: металеві, керамічні, сапфірові '
        'брекети, лігуючі та самолігуючі системи.',
    ),
    (
        'Брекет-системи в Стоматології Оніщука, Луцьк: металеві, керамічні, сапфірові '
        'брекети, лігуючі та самолігуючі системи. Індивідуальний підхід до вирівнювання зубів.',
        'Брекет-системи в Зубрум, Луцьк: металеві, керамічні, сапфірові '
        'брекети, лігуючі та самолігуючі системи. Індивідуальний підхід до вирівнювання зубів.',
    ),
]


def _replace(value: str) -> str:
    for old, new in REPLACEMENTS:
        value = value.replace(old, new)
    return value


def rename_clinic_content(apps, schema_editor):
    HeroSection = apps.get_model('content', 'HeroSection')
    AboutSection = apps.get_model('content', 'AboutSection')
    BreketiPage = apps.get_model('content', 'BreketiPage')

    for model, fields in (
        (HeroSection, ('badge',)),
        (AboutSection, ('title',)),
        (BreketiPage, ('meta_description',)),
    ):
        try:
            obj = model.objects.get(pk=1)
        except model.DoesNotExist:
            continue
        changed = []
        for field in fields:
            current = getattr(obj, field)
            updated = _replace(current)
            if updated != current:
                setattr(obj, field, updated)
                changed.append(field)
        if changed:
            obj.save(update_fields=changed)


class Migration(migrations.Migration):

    dependencies = [
        ('content', '0003_remove_contactformsettings'),
    ]

    operations = [
        migrations.RunPython(rename_clinic_content, migrations.RunPython.noop),
    ]
