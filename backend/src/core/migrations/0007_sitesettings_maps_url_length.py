from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('core', '0006_rename_zubrum_to_zubroom'),
    ]

    operations = [
        migrations.AlterField(
            model_name='sitesettings',
            name='maps_url',
            field=models.URLField(
                default=(
                    'https://www.google.com/maps/place/'
                    '%D0%A1%D1%82%D0%BE%D0%BC%D0%B0%D1%82%D0%BE%D0%BB%D0%BE%D0%B3%D1%96%D1%8F+'
                    '%D0%9E%D0%BD%D1%96%D1%89%D1%83%D0%BA%D0%B0/@50.7633323,25.3589609,17z/'
                    'data=!3m1!4b1!4m6!3m5!1s0x4725976cb6a676bb%3A0x6c353a802a4bc9cc!'
                    '8m2!3d50.7633323!4d25.3589609!16s%2Fg%2F11fn58f49q'
                ),
                max_length=500,
                verbose_name='Google Maps',
            ),
        ),
    ]
