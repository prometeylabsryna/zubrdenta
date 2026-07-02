from django.conf import settings

from src.content.models import ContactsSection, ServicesSection
from src.content.models_media import SiteImage

from .cache_utils import cache_get_or_set
from .models import SiteSettings


def site_context(request):
    return {
        'site': cache_get_or_set('settings', SiteSettings.load),
        'site_url': settings.SITE_URL.rstrip('/'),
        'services_section': cache_get_or_set('services_section', ServicesSection.load),
        'contacts_section': cache_get_or_set('contacts_section', ContactsSection.load),
        'site_images': cache_get_or_set('site_images', SiteImage.load_dict),
    }
