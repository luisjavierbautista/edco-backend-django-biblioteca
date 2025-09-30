from django.urls import path
from prestamos.views import create_book_lending, list_book_lendings, update_book_lending, delete_book_lending, detail_book_lending, search_book_lendings

app_name = 'prestamos'

urlpatterns = [
    path('crear/', create_book_lending, name='create_book_lending'),
    path('listar/', list_book_lendings, name='list_book_lendings'),
    path('editar/<int:id>/', update_book_lending, name='update_book_lending'),
    path('eliminar/<int:id>/', delete_book_lending, name='delete_book_lending'),
    path('detalle/<int:id>/', detail_book_lending, name='detail_book_lending'),
    path('buscar/', search_book_lendings, name='search_book_lendings'),
]