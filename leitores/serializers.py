from rest_framework import serializers
from .models import Leitor

class LeitorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Leitor
        fields = ['nome', 'email', 'data_cadastro']
        exclude = ['senha']