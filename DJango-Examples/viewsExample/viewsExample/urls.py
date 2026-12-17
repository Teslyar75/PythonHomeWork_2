from django.contrib import admin
from django.urls import path, include
from viewsApp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='home'),
    path('views/', include('viewsApp.urls')),
]
