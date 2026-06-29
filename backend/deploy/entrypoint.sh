#!/bin/sh
set -e

echo "Waiting for database..."
python3 <<'PY'
import os
import sys
import time

import psycopg2

host = os.environ.get("DB_HOST", "localhost")
port = os.environ.get("DB_PORT", "5432")
name = os.environ.get("DB_NAME", "stom_onishchuk")
user = os.environ.get("DB_USER", "postgres")
password = os.environ.get("DB_PASSWORD", "")

for attempt in range(30):
    try:
        psycopg2.connect(
            dbname=name,
            user=user,
            password=password,
            host=host,
            port=port,
        ).close()
        break
    except psycopg2.OperationalError:
        if attempt == 29:
            sys.exit("Database is not available.")
        time.sleep(2)
PY

python3 manage.py migrate --noinput
python3 manage.py collectstatic --noinput

python3 <<'PY'
import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.production")
django.setup()

from django.core.management import call_command

from src.core.models import SiteSettings

fixture = "deploy/fixtures/site_content.json"
if not SiteSettings.objects.exists() and os.path.isfile(fixture):
    print("Importing site content fixture (first deploy)...")
    try:
        call_command("loaddata", fixture, verbosity=1)
    except Exception as exc:
        print(f"Fixture import skipped: {exc}")
PY

python3 manage.py load_initial_content

if [ -n "$DJANGO_SUPERUSER_USERNAME" ] && [ -n "$DJANGO_SUPERUSER_PASSWORD" ]; then
  python3 manage.py createsuperuser \
    --noinput \
    --username "$DJANGO_SUPERUSER_USERNAME" \
    --email "${DJANGO_SUPERUSER_EMAIL:-admin@zubroom.com.ua}" \
    2>/dev/null || true
fi

python3 manage.py check --deploy

exec "$@"
