from rest_framework import routers, serializers, viewsets
from libros.models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['title', 'author', 'isbn', 'publication_date', 'pages', 'available']