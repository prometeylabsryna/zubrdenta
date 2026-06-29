from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('content', '0002_contactformsettings_contactssection_servicessection_and_more'),
    ]

    operations = [
        migrations.DeleteModel(
            name='ContactFormSettings',
        ),
        migrations.RunSQL(
            sql='DROP TABLE IF EXISTS leads_appointmentrequest;',
            reverse_sql=migrations.RunSQL.noop,
        ),
    ]
