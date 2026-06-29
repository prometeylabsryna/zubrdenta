from django.db import migrations

OLD_FAVICONS = {
    'favicon_16': 'assets/images/6771a764cb920594a8c9f1c1_optimized.png',
    'favicon_32': 'assets/images/6771a765765b77607f33f4cb_optimized.png',
    'apple_touch': 'assets/images/6771a76dcb920594a8c9f1e3_optimized.png',
}

NEW_FAVICONS = {
    'favicon_16': 'assets/images/brand/favicon-16.png',
    'favicon_32': 'assets/images/brand/favicon-32.png',
    'apple_touch': 'assets/images/brand/apple-touch-180.png',
}


def update_favicon_paths(apps, schema_editor):
    SiteImage = apps.get_model('content', 'SiteImage')
    for key, new_path in NEW_FAVICONS.items():
        old_path = OLD_FAVICONS[key]
        SiteImage.objects.filter(
            key=key,
            image='',
            static_path=old_path,
        ).update(static_path=new_path)


def revert_favicon_paths(apps, schema_editor):
    SiteImage = apps.get_model('content', 'SiteImage')
    for key, old_path in OLD_FAVICONS.items():
        new_path = NEW_FAVICONS[key]
        SiteImage.objects.filter(
            key=key,
            image='',
            static_path=new_path,
        ).update(static_path=old_path)


class Migration(migrations.Migration):
    dependencies = [
        ('content', '0005_rename_zubrum_to_zubroom'),
    ]

    operations = [
        migrations.RunPython(update_favicon_paths, revert_favicon_paths),
    ]
