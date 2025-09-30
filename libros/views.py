from django.shortcuts import render, redirect, get_object_or_404
from libros.models import Book
from libros.forms import BookForm, SearchBookForm

def create_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('libros:list_books')
    else:
        form = BookForm()
    return render(request, 'crear_libro.html', {'form': form})

def list_books(request):
    books = Book.objects.all()
    return render(request, 'listar_libros.html', {'books': books})

def update_book(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('libros:detail_book', id=book.id)
    else:
        form = BookForm(instance=book)
    return render(request, 'editar_libro.html', {'form': form, 'book': book})

def delete_book(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('libros:list_books')

def detail_book(request, id):
    book = get_object_or_404(Book, id=id)
    return render(request, 'detalle_libro.html', {'book': book})

def search_books(request):
    if request.method == 'POST':
        search_query = request.POST.get('q')
        if search_query:
            books = Book.objects.filter(title__icontains=search_query)
            return render(request, 'buscar_libros.html', {'books': books})
    else:
        form = SearchBookForm()
        
    return render(request, 'buscar_libros.html', {'form': form})


