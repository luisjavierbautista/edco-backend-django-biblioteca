from django import forms
from libros.models import Book
from usuarios.models import User

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'isbn', 'publication_date', 'pages']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingresa el título del libro'
            }),
            'author': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingresa el autor del libro'
            }),
            'isbn': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingresa el ISBN del libro'
            }),
            'publication_date': forms.DateInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingresa la fecha de publicación del libro'
            }),
            'pages': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingresa el número de páginas del libro'
            }),
        }

class SearchBookForm(forms.Form):
    q = forms.CharField(
        label='Buscar',
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Buscar libro'
        })
    )
    class Meta:
        model = Book
        fields = ['title']