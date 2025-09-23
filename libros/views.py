from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from libros.models import Book
import json

# Create your views here.
def index(request):
      return HttpResponse(
         "¡Bienvenido a la Biblioteca Virtual!"
      )

def listar_libros(request):
      books = Book.objects.all()
      books_list = [book.to_dict() for book in books]
      return JsonResponse(
         {
            "message": "Lista de libros",
            "books": books_list
         }
      )


def crear_libro(request):
      json_data = json.loads(request.body)
      title = json_data.get("title")
      author = json_data.get("author")
      isbn = json_data.get("isbn")
      publication_date = json_data.get("publication_date")
      pages = json_data.get("pages")
      available = json_data.get("available", True)
      
      book = Book(
         title=title,
         author=author,
         isbn=isbn,
         publication_date=publication_date,
         pages=pages,
         available=available
      )
      book.save()
      return JsonResponse(
         {
            "message": "Libro creado",
            "book": book.to_dict()
         }
      )

def editar_libro(request):
      id = request.GET.get("id")
      book = Book.objects.get(id=id)
      json_data = json.loads(request.body)
      title = json_data.get("title")
      author = json_data.get("author")
      isbn = json_data.get("isbn")
      publication_date = json_data.get("publication_date")
      pages = json_data.get("pages")
      available = json_data.get("available", True)

      book.title = title
      book.author = author
      book.isbn = isbn
      book.publication_date = publication_date
      book.pages = pages
      book.available = available
      book.save()
      return JsonResponse(
         {
            "message": "Libro editado",
            "book": book.to_dict()
         }
      )

def eliminar_libro(request):
      id = request.GET.get("id")
      book = Book.objects.get(id=id)
      book.delete()
      return JsonResponse(
         {
            "message": "Libro eliminado",
            "book": book.to_dict()
         }
      )