from django.views.generic import TemplateView

from src.content.models import (
    AboutPillar,
    AboutSection,
    BracesTeaser,
    HeroSection,
    Service,
)


class HomeView(TemplateView):
    template_name = 'pages/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'page_title': 'ЗубRoom',
                'hero': HeroSection.load(),
                'about': AboutSection.load(),
                'about_pillars': AboutPillar.objects.filter(is_active=True),
                'services': Service.objects.filter(is_active=True),
                'braces_teaser': BracesTeaser.load(),
            }
        )
        return context
