from django import forms
from prestamos.models import BookLending
from libros.models import Book
from usuarios.models import User

class BookLendingForm(forms.ModelForm):
    class Meta:
        model = BookLending
        fields = ['book', 'user', 'return_date']
        widgets = {
            'book': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'Selecciona el libro'
            }),
            'user': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'Selecciona el usuario'
            }),
            'return_date': forms.DateInput(attrs={
                'class': 'form-control',
                'placeholder': 'Selecciona la fecha de devolución'
            })
        }

class SearchBookLendingForm(forms.Form):
    q = forms.CharField(
        label='Buscar',
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Buscar prestamo'
        })
    )
    class Meta:
        model = BookLending
        fields = ['book']