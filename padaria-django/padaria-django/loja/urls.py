from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('adicionar/<int:produto_id>/', views.adicionar, name='adicionar'),
    path('diminuir/<int:produto_id>/', views.diminuir, name='diminuir'),
    path('remover/<int:produto_id>/', views.remover, name='remover'),
    path('carrinho/', views.carrinho, name='carrinho'),
    path('finalizar/', views.finalizar, name='finalizar'),
    path('pedido/<int:pedido_id>/', views.confirmacao, name='confirmacao'),
]
