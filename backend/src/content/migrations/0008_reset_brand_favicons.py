from django.db import migrations

BRAND_FAVICONS = {
    'favicon_16': 'assets/images/brand/favicon-16.png',
    'favicon_32': 'assets/images/brand/favicon-32.png',
    'apple_touch': 'assets/images/brand/apple-touch-180.png',
}

LEGACY_FAVICONS = {
    'favicon_16': 'assets/images/6771a764cb920594a8c9f1c1_optimized.png',
    'favicon_32': 'assets/images/6771a765765b77607f33f4cb_optimized.png',
    'apple_touch': 'assets/images/6771a76dcb920594a8c9f1e3_optimized.png',
}


def reset_brand_favicons(apps, schema_editor):
    SiteImage = apps.get_model('content', 'SiteImage')
    for key, static_path in BRAND_FAVICONS.items():
        SiteImage.objects.filter(key=key).update(
            static_path=static_path,
            image='',
        )


def revert_brand_favicons(apps, schema_editor):
    SiteImage = apps.get_model('content', 'SiteImage')
    for key, static_path in LEGACY_FAVICONS.items():
        SiteImage.objects.filter(key=key).update(static_path=static_path)


class Migration(migrations.Migration):

    dependencies = [
        ('content', '0007_mascot_image_proxy'),
    ]

    operations = [
        migrations.RunPython(reset_brand_favicons, revert_brand_favicons),
    ]
