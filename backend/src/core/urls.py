from django.contrib.sitemaps.views import sitemap
from django.urls import path

from .sitemaps import StaticViewSitemap, robots_txt
from .views import HomeView

app_name = 'core'

sitemaps = {'pages': StaticViewSitemap}

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('robots.txt', robots_txt, name='robots'),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='sitemap'),
]
