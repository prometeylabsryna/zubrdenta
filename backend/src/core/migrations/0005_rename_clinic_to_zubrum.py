from django.db import migrations

OLD_NEW = {
    'Стоматологія Оніщука': 'Зубрум',
    'ЗубRoom стоматологія': 'Зубрум',
}


def rename_clinic(apps, schema_editor):
    SiteSettings = apps.get_model('core', 'SiteSettings')
    try:
        site = SiteSettings.objects.get(pk=1)
    except SiteSettings.DoesNotExist:
        return
    if site.site_name in OLD_NEW:
        site.site_name = OLD_NEW[site.site_name]
    if site.footer_copyright in OLD_NEW:
        site.footer_copyright = OLD_NEW[site.footer_copyright]
    site.save(update_fields=['site_name', 'footer_copyright'])


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0004_fix_maps_place_url'),
    ]

    operations = [
        migrations.RunPython(rename_clinic, migrations.RunPython.noop),
    ]
