from django.shortcuts import render, redirect
from prestamos.forms import BookLendingForm, SearchBookLendingForm
from prestamos.models import BookLending
# Create your views here.

def create_book_lending(request):
    if request.method == 'POST':
        form = BookLendingForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('prestamos:list_book_lendings')
    else:
        form = BookLendingForm()
    return render(request, 'crear_prestamo.html', {'form': form})

def list_book_lendings(request):
    book_lendings = BookLending.objects.all()
    return render(request, 'listar_prestamos.html', {'book_lendings': book_lendings})

def update_book_lending(request, id):
    book_lending = BookLending.objects.get(id=id)
    if request.method == 'POST':
        form = BookLendingForm(request.POST, instance=book_lending)
        if form.is_valid():
            form.save()
            return redirect('prestamos:list_book_lendings')
    else:
        form = BookLendingForm(instance=book_lending)
    return render(request, 'editar_prestamo.html', {'form': form, 'book_lending': book_lending})

def delete_book_lending(request, id):
    book_lending = BookLending.objects.get(id=id)
    book_lending.delete()
    return redirect('prestamos:list_book_lendings')

def detail_book_lending(request, id):
    book_lending = BookLending.objects.get(id=id)
    return render(request, 'detalle_prestamo.html', {'book_lending': book_lending})

def search_book_lendings(request):
    if request.method == 'POST':
        search_query = request.POST.get('q')
        if search_query:
            book_lendings = BookLending.objects.filter(book__title__icontains=search_query)
            return render(request, 'buscar_prestamos.html', {'book_lendings': book_lendings})
    else:
        form = SearchBookLendingForm()
    return render(request, 'buscar_prestamos.html', {'form': form})
    