from django.urls import path

from .views import BreketiView

app_name = 'content'

urlpatterns = [
    path('breketi/', BreketiView.as_view(), name='breketi'),
]
