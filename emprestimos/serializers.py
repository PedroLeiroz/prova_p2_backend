from rest_framework import serializers
from .models import Emprestimo

class EmprestimoSerializer(serializers.ModelSerializer):
    leitor_nome = serializers.CharField(source='leitor.nome', read_only=True)
    livro_nome = serializers.CharField(source='livro.nome', read_only=True)

    class Meta:
        model = Emprestimo
        fields = ['id', 'data_emprestimo', 'data_devolucao', 'status', 'leitor', 'livro',
                'leitor_nome','livro_nome',
        ]
