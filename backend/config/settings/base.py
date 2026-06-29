from pathlib import Path

from decouple import config
from django.templatetags.static import static
from django.urls import reverse_lazy

BASE_DIR = Path(__file__).resolve().parent.parent.parent
PROJECT_ROOT = BASE_DIR.parent

SECRET_KEY = config('SECRET_KEY', default='')

DEBUG = False

ALLOWED_HOSTS = config(
    'ALLOWED_HOSTS',
    default='localhost,127.0.0.1',
    cast=lambda v: [s.strip() for s in v.split(',') if s.strip()],
)

SITE_URL = config('SITE_URL', default='https://zubroom.com.ua')

INSTALLED_APPS = [
    'unfold',
    'unfold.contrib.filters',
    'unfold.contrib.forms',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.sitemaps',
    'tinymce',
    'django_htmx',
    'src.core',
    'src.content',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'django_htmx.middleware.HtmxMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'src.core.context_processors.site_context',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': config('DB_NAME', default='stom_onishchuk'),
        'USER': config('DB_USER', default='postgres'),
        'PASSWORD': config('DB_PASSWORD', default=''),
        'HOST': config('DB_HOST', default='localhost'),
        'PORT': config('DB_PORT', default='5432'),
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
        'OPTIONS': {'min_length': 12},
    },
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'uk'
TIME_ZONE = 'Europe/Kyiv'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [
    PROJECT_ROOT / 'newdesign',
    ('django', BASE_DIR / 'static'),
]

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

STORAGES = {
    'default': {
        'BACKEND': 'django.core.files.storage.FileSystemStorage',
    },
    'staticfiles': {
        'BACKEND': 'whitenoise.storage.CompressedManifestStaticFilesStorage',
    },
}

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'verbose',
        },
    },
    'root': {'handlers': ['console'], 'level': 'WARNING'},
    'loggers': {
        'src': {'handlers': ['console'], 'level': 'INFO', 'propagate': False},
        'django': {'handlers': ['console'], 'level': 'WARNING', 'propagate': False},
    },
}

CONTACT_EMAIL = config('CONTACT_EMAIL', default='stom.onishchuk@gmail.com')
DEFAULT_FROM_EMAIL = config('DEFAULT_FROM_EMAIL', default='noreply@zubroom.com.ua')

TINYMCE_DEFAULT_CONFIG = {
    'height': 320,
    'menubar': False,
    'plugins': 'link lists code',
    'toolbar': 'undo redo | bold italic | bullist numlist | link | code',
    'content_css': False,
    'skin': 'oxide',
}

UNFOLD = {
    'SITE_TITLE': 'ЗубRoom',
    'SITE_HEADER': 'Редагування сайту',
    'SITE_SYMBOL': 'dentistry',
    'SITE_URL': '/',
    'SITE_LOGO': {
        'light': lambda request: static('assets/images/zubroom-logo.svg'),
        'dark': lambda request: static('assets/images/zubroom-logo.svg'),
    },
    'SITE_FAVICONS': [
        {
            'rel': 'shortcut icon',
            'href': lambda request: static('assets/images/brand/favicon-16.png') + '?v=10',
            'type': 'image/png',
            'sizes': '16x16',
        },
        {
            'rel': 'icon',
            'href': lambda request: static('assets/images/brand/favicon-32.png') + '?v=10',
            'type': 'image/png',
            'sizes': '32x32',
        },
        {
            'rel': 'icon',
            'href': lambda request: static('assets/images/brand/favicon-48.png') + '?v=10',
            'type': 'image/png',
            'sizes': '48x48',
        },
        {
            'rel': 'apple-touch-icon',
            'href': lambda request: static('assets/images/brand/apple-touch-180.png') + '?v=10',
            'type': 'image/png',
            'sizes': '180x180',
        },
    ],
    'SHOW_HISTORY': True,
    'COLORS': {
        'primary': {
            '50': '#fff4ec',
            '100': '#ffe8cc',
            '200': '#ffd4a8',
            '300': '#ffc832',
            '400': '#f5a820',
            '500': '#f37021',
            '600': '#e06818',
            '700': '#d65a10',
            '800': '#b84a0c',
            '900': '#8f3909',
            '950': '#5c2406',
        },
    },
    'STYLES': [
        lambda request: static('django/css/admin-brand.css'),
    ],
    'SIDEBAR': {
        'show_search': True,
        'show_all_applications': False,
        'navigation': [
            {
                'title': 'Сайт',
                'separator': False,
                'items': [
                    {
                        'title': 'Налаштування клініки',
                        'icon': 'settings',
                        'link': reverse_lazy('admin:core_sitesettings_changelist'),
                    },
                    {
                        'title': 'Зображення',
                        'icon': 'image',
                        'link': reverse_lazy('admin:content_siteimage_changelist'),
                    },
                    {
                        'title': 'Зубрики',
                        'icon': 'pets',
                        'link': reverse_lazy('admin:content_mascotimage_changelist'),
                    },
                ],
            },
            {
                'title': 'Головна сторінка',
                'separator': True,
                'items': [
                    {
                        'title': 'Герой (банер)',
                        'icon': 'campaign',
                        'link': reverse_lazy('admin:content_herosection_changelist'),
                    },
                    {
                        'title': 'Про нас',
                        'icon': 'info',
                        'link': reverse_lazy('admin:content_aboutsection_changelist'),
                    },
                    {
                        'title': 'Переваги',
                        'icon': 'star',
                        'link': reverse_lazy('admin:content_aboutpillar_changelist'),
                    },
                    {
                        'title': 'Послуги',
                        'icon': 'medical_services',
                        'link': reverse_lazy('admin:content_servicessection_changelist'),
                    },
                    {
                        'title': 'Список послуг',
                        'icon': 'list',
                        'link': reverse_lazy('admin:content_service_changelist'),
                    },
                    {
                        'title': 'Тизер брекетів',
                        'icon': 'straighten',
                        'link': reverse_lazy('admin:content_bracesteaser_changelist'),
                    },
                    {
                        'title': 'Контакти',
                        'icon': 'contact_phone',
                        'link': reverse_lazy('admin:content_contactssection_changelist'),
                    },
                ],
            },
            {
                'title': 'Брекет-система',
                'separator': True,
                'items': [
                    {
                        'title': 'Сторінка брекетів',
                        'icon': 'article',
                        'link': reverse_lazy('admin:content_breketipage_changelist'),
                    },
                    {
                        'title': 'Групи брекетів',
                        'icon': 'category',
                        'link': reverse_lazy('admin:content_bracketgroup_changelist'),
                    },
                    {
                        'title': 'Типи брекетів',
                        'icon': 'format_list_bulleted',
                        'link': reverse_lazy('admin:content_brackettype_changelist'),
                    },
                ],
            },
        ],
    },
}
