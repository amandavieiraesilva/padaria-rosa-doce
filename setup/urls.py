from django.contrib import admin
from django.urls import path
from loja.views import index

admin.site.site_header = "Padaria Rosa Doce — Administração"
admin.site.site_title = "Padaria Rosa Doce"
admin.site.index_title = "Gestão de Produtos e Pedidos"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),
]