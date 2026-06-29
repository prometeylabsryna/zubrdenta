from django.db import migrations


def rename_brand(apps, schema_editor):
    SiteSettings = apps.get_model('core', 'SiteSettings')
    try:
        site = SiteSettings.objects.get(pk=1)
    except SiteSettings.DoesNotExist:
        return
    updated = False
    for field in ('site_name', 'footer_copyright'):
        value = getattr(site, field, '')
        if 'Зубрум' in value:
            setattr(site, field, value.replace('Зубрум', 'ЗубRoom'))
            updated = True
    if updated:
        site.save(update_fields=['site_name', 'footer_copyright'])


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0005_rename_clinic_to_zubrum'),
    ]

    operations = [
        migrations.RunPython(rename_brand, migrations.RunPython.noop),
    ]
