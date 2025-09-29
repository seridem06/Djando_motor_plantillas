from django.urls import path
from . import views

app_name = 'tienda'  # Namespace para las URLs

urlpatterns = [
    path('', views.index, name='index'),
    path('productos/', views.lista_productos, name='lista_productos'),
    path('producto/', views.producto_general, name='producto_general'),  # Nueva URL
    path('producto/<int:producto_id>/', views.producto, name='producto'),
    path('redirect/', views.producto_redirect, name='producto_redirect'),
    path('categoria/<int:categoria_id>/', views.categoria, name='categoria'),
]