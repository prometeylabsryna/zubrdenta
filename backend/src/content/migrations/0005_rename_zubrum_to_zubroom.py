from django.db import migrations


def rename_brand_content(apps, schema_editor):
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
            if 'Зубрум' in current:
                setattr(obj, field, current.replace('Зубрум', 'ЗубRoom'))
                changed.append(field)
        if changed:
            obj.save(update_fields=changed)


class Migration(migrations.Migration):

    dependencies = [
        ('content', '0004_rename_clinic_to_zubrum'),
    ]

    operations = [
        migrations.RunPython(rename_brand_content, migrations.RunPython.noop),
    ]
