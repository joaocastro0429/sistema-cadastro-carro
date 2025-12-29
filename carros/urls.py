from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_carros, name='lista_carros'),
    path('carro/<int:pk>/', views.detalhe_carro, name='detalhe_carro'),
    path('carro/novo/', views.criar_carro, name='criar_carro'),
    path('carro/<int:pk>/editar/', views.editar_carro, name='editar_carro'),
    path('carro/<int:pk>/deletar/', views.deletar_carro, name='deletar_carro'),
]

