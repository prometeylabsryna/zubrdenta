from decouple import config

from .base import *  # noqa: F403

SECRET_KEY = config('SECRET_KEY', default='dev-only-insecure-key-do-not-use-in-prod')

DEBUG = True

ALLOWED_HOSTS = ['localhost', '127.0.0.1', '0.0.0.0']

DATABASES['default'] = {  # noqa: F405
    'ENGINE': 'django.db.backends.sqlite3',
    'NAME': BASE_DIR / 'db.sqlite3',  # noqa: F405
}

EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

STORAGES['staticfiles']['BACKEND'] = (  # noqa: F405
    'django.contrib.staticfiles.storage.StaticFilesStorage'
)
