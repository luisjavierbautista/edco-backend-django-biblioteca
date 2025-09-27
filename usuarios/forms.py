# forms.py
from django import forms
from usuarios.models import User

class RegistroUsuarioForm(forms.Form):
    name = forms.CharField(
    max_length=100,
    widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Ingresa tu nombre'
        })
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Ingresa tu email'
        })
    )
    age = forms.IntegerField(
        min_value=18,
        max_value=120,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ingresa tu edad'
        })
    )


class UsuarioForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ['name', 'email', 'age']
        widgets = {
            'name': forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ingresa tu nombre'
            })
        ,
        'email': forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ingresa tu email'
        }),
        'age': forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ingresa tu edad'
        })
        }

class ImportarUsuariosForm(forms.Form):
    usuarios = forms.FileField(
        label='Archivo Excel de Usuarios',
        help_text='Selecciona un archivo Excel (.xlsx) con los datos de usuarios. Formato: Nombre, Email, Edad, Activo',
        widget=forms.FileInput(attrs={
            'class': 'form-control',
            'accept': '.xlsx,.xls',
            'placeholder': 'Selecciona archivo Excel'
        })
    )
    
    def clean_usuarios(self):
        archivo = self.cleaned_data.get('usuarios')
        if archivo:
            if not archivo.name.endswith(('.xlsx', '.xls')):
                raise forms.ValidationError('Solo se permiten archivos Excel (.xlsx, .xls)')
            if archivo.size > 5 * 1024 * 1024:  # 5MB máximo
                raise forms.ValidationError('El archivo no puede ser mayor a 5MB')
        return archivo