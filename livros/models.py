from django.db import models


class Livro(models.Model):

    
    
    titulo = models.CharField(max_length=100)
    autor = models.CharField(max_length=100)
    genero = models.CharField(max_length=128)
    ano_publicacao = models.DateTimeField(auto_now_add=True)
    
    
    def __str__(self):
            return self.titulo