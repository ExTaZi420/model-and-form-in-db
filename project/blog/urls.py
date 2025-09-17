from . import views
from django.urls import path
from django.views.generic import TemplateView


urlspatterns = [
    path('index/', TemplateView.as_view(template_name = 'index.html', extra_context = {"mess": "Academy TOP"})),
    path('home/', TemplateView.as_view(template_name = 'base.html')),
    path("", views.text_form_view)
]