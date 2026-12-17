from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="main_page"),
    path('request/', views.request_view, name="request_page"),
    path('post/', views.post_view, name="post_page"),
    path('json/', views.json_view, name="json_page"),
    path('product/', views.ProductView.as_view(), name="product_page"),
    
    # URL-маршруты для управления задачами
    path('tasks/', views.task_list, name='task_list'),
    path('tasks/add/', views.task_add, name='task_add'),
    path('tasks/delete/<int:task_id>/', views.task_delete, name='task_delete'),
]
