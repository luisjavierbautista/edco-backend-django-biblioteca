from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from libros.models import Book
from libros.serializers import BookSerializer
from rest_framework import viewsets



# Create your views here.
class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    
