from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="template_start_page"),
    path('/text-format', views.text_format, name="template_text_format")
]
