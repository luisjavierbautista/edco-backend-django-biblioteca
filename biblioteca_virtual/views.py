from django.shortcuts import render
from django.db.models import Count, Q
from usuarios.models import User
from libros.models import Book
from prestamos.models import BookLending


def dashboard(request):
    """
    Vista del dashboard principal que muestra estadísticas de todos los módulos
    """
    # Estadísticas de usuarios
    total_usuarios = User.objects.count()
    usuarios_activos = User.objects.filter(active=True).count()
    
    # Estadísticas de libros
    total_libros = Book.objects.count()
    libros_disponibles = Book.objects.filter(available=True).count()
    
    # Estadísticas de préstamos
    total_prestamos = BookLending.objects.count()
    prestamos_activos = BookLending.objects.filter(return_date__isnull=True).count()
    
    context = {
        'total_usuarios': total_usuarios,
        'usuarios_activos': usuarios_activos,
        'total_libros': total_libros,
        'libros_disponibles': libros_disponibles,
        'total_prestamos': total_prestamos,
        'prestamos_activos': prestamos_activos,
    }
    
    return render(request, 'dashboard.html', context)
