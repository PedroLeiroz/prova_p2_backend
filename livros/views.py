from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Livro
from .serializers import LivroSerializer


@api_view(['GET', 'POST'])
def livros_lista(request):
    if request.method == 'GET':
        livros = Livro.objects.all()
        serializer = LivroSerializer(livros, many=True)
        return Response(serializer.data)

    serializer = LivroSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def livros_detalhe(request, id):
    try:
        livros = Livro.objects.get(id=id)
    except Livro.DoesNotExist:
        return Response({'detail': 'Livro não encontrada.'}, status=status.HTTP_404_NOT_FOUND)
    if request.method == 'GET':
        serializer = LivroSerializer(livros)
        return Response(serializer.data)
    if request.method == 'DELETE':
        livros.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
   
    parcial = request.method == 'PATCH'
    serializer = LivroSerializer(livros, data=request.data, partial=parcial)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def listar_livros_pendentes(request):
    livros = Livro.objects.all()
    serializer = LivroSerializer(livros, many=True)
    return Response(serializer.data)