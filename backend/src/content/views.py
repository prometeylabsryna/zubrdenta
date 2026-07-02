from django.views.generic import TemplateView

from src.core.cache_utils import cache_get_or_set

from .models import BracketGroup, BreketiPage


class BreketiView(TemplateView):
    template_name = 'breketi/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        page = cache_get_or_set('breketi_page', BreketiPage.load)
        context.update(
            {
                'page_title': 'Брекет-система — ЗубRoom',
                'active_nav': 'breketi',
                'breketi_page': page,
                'bracket_groups': BracketGroup.objects.prefetch_related('types').all(),
                'meta_description': page.meta_description,
            }
        )
        return context
