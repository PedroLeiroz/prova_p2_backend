from django.urls import path
from .views import livros_lista, livros_detalhe, listar_livros_pendentes

urlpatterns = [
    path('livros/', livros_lista),
    path('livros/pendentes/', listar_livros_pendentes),
    path('livros/<int:id>/', livros_detalhe),
    ]