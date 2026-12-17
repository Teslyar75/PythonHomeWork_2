from django.urls import path
from . import views

"""
path("/dynamic/<int:id>")
path("/dynamic/<str:name>")
path("/dynamic/<slug:slug>")
path("/dynamic/<uuid:uuid>")
path("/dynamic/<path:path>")
path("/dynamic/<int:id>/<str:name>/<slug:slug>/<uuid:uuid>/<path:path>")
"""

urlpatterns = [
    path('', views.index, name="main_page"),
    path('request/', views.request_view, name="request_page"),
    path('post/', views.post_view, name="post_page"),
    path('json/', views.json_view, name="json_page"),
    path('products/', views.ProductView.as_view(), name="product_page"),
    path('product/<uuid:id>/', views.get_product_by_id, name="product_by_id"),
]