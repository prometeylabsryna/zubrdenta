from django.conf import settings

from src.content.models import ContactsSection, ServicesSection
from src.content.models_media import SiteImage

from .models import SiteSettings


def site_context(request):
    return {
        'site': SiteSettings.load(),
        'site_url': settings.SITE_URL.rstrip('/'),
        'services_section': ServicesSection.load(),
        'contacts_section': ContactsSection.load(),
        'site_images': SiteImage.load_dict(),
    }
