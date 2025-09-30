from django.urls import path
from libros.views import create_book, list_books, update_book, delete_book, detail_book, search_books

app_name = 'libros'

urlpatterns = [
    path('crear/', create_book, name='create_book'),
    path('listar/', list_books, name='list_books'),
    path('editar/<int:id>/', update_book, name='update_book'),
    path('eliminar/<int:id>/', delete_book, name='delete_book'),
    path('detalle/<int:id>/', detail_book, name='detail_book'),
    path('buscar/', search_books, name='search_books'),
]