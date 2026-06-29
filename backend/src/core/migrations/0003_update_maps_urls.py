from django.db import migrations

DEFAULT_MAPS_URL = (
    'https://www.google.com/maps/place/'
    '%D0%A1%D1%82%D0%BE%D0%BC%D0%B0%D1%82%D0%BE%D0%BB%D0%BE%D0%B3%D1%96%D1%8F+'
    '%D0%9E%D0%BD%D1%96%D1%89%D1%83%D0%BA%D0%B0/@50.7633323,25.3589609,17z'
)
DEFAULT_MAPS_EMBED_URL = (
    'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d2523.660296093313!'
    '!2d25.3589609!3d50.7633323!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!'
    '!1s0x4725976cb6a676bb%3A0x6c353a802a4bc9cc!2z0KHRgtC-0LzQsNGC0L7Qu9C-0LPRltGPINCe0L3RltGJ0YPQutCw'
    '!5e0!3m2!1suk!2sua!4v1736524965805!5m2!1suk!2sua'
)
OLD_MAPS_EMBED_PREFIX = 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d2520.8'


def update_maps_urls(apps, schema_editor):
    SiteSettings = apps.get_model('core', 'SiteSettings')
    for settings in SiteSettings.objects.all():
        if settings.maps_embed_url.startswith(OLD_MAPS_EMBED_PREFIX):
            settings.maps_embed_url = DEFAULT_MAPS_EMBED_URL
        if 'maps.google.com/?q=' in settings.maps_url:
            settings.maps_url = DEFAULT_MAPS_URL
        settings.save(update_fields=['maps_url', 'maps_embed_url'])


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0002_sitesettings_footer_copyright_and_more'),
    ]

    operations = [
        migrations.RunPython(update_maps_urls, migrations.RunPython.noop),
    ]
