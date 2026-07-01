from django.db import migrations

FAVICON_PATH = 'assets/images/brand/favicon.png'
FAVICON_KEYS = ('favicon_16', 'favicon_32', 'apple_touch')

PREVIOUS_PATHS = {
    'favicon_16': 'assets/images/brand/favicon-16.png',
    'favicon_32': 'assets/images/brand/favicon-32.png',
    'apple_touch': 'assets/images/brand/apple-touch-180.png',
}


def unify_favicon_path(apps, schema_editor):
    SiteImage = apps.get_model('content', 'SiteImage')
    for key in FAVICON_KEYS:
        SiteImage.objects.filter(key=key).update(
            static_path=FAVICON_PATH,
            image='',
        )


def revert_unify_favicon_path(apps, schema_editor):
    SiteImage = apps.get_model('content', 'SiteImage')
    for key, static_path in PREVIOUS_PATHS.items():
        SiteImage.objects.filter(key=key).update(static_path=static_path)


class Migration(migrations.Migration):

    dependencies = [
        ('content', '0008_reset_brand_favicons'),
    ]

    operations = [
        migrations.RunPython(unify_favicon_path, revert_unify_favicon_path),
    ]
