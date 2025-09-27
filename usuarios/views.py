# Create your views here.
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.views.generic import ListView
from usuarios.models import User, Address
from usuarios.forms import RegistroUsuarioForm, UsuarioForm, ImportarUsuariosForm
from openpyxl import Workbook, load_workbook
from datetime import datetime
from django.template.loader import render_to_string
from weasyprint import HTML, CSS
from django.contrib import messages
import tempfile
import os



def inicio_usuarios(request):

    mensaje = "<h1>Bienvenido al módulo de usuarios</h1>"
    mensaje += "<p>Aquí podrás registrarte e iniciar sesión</p>"

    return HttpResponse(
        mensaje
    )

class VistaListarUsuarios(ListView):
    model = User
    template_name = 'listar_usuarios.html'
    context_object_name = 'usuarios'
    ordering = ['name']
    paginate_by = 10

def listar_usuarios_http(request):
    usuarios = User.objects.all()
    mensaje = "<h1>Lista de usuarios</h1>"
    mensaje += "<p>Aquí podrás ver la lista de usuarios</p>"
    mensaje += "<ul>"
    for usuario in usuarios:
        mensaje += f"<li>{usuario.name} ({usuario.email})</li>"
    mensaje += "</ul>"
    mensaje += f"<p>Total de usuarios: {usuarios.count()}</p>"
    return HttpResponse(mensaje)

def dar_detalle_usuario_http(request, id):
    usuario = User.objects.get(id=id)
    mensaje = "<h1>Detalle del usuario</h1>"
    mensaje += "<p>Aquí podrás ver el detalle del usuario</p>"
    mensaje += f"<li>{usuario.name} ({usuario.email})</li>"
    return HttpResponse(mensaje)

def dar_detalle_usuario_template(request, id):
    usuario = User.objects.get(id=id)
    return render(request, 'ver_usuario.html', {'usuario': usuario})


def listar_usuarios_template(request):
    usuarios = User.objects.all()
    return render(request, 'listar_usuarios.html', {'usuarios': usuarios})


def listar_usuarios_sql(request):

    raw_query = "SELECT * FROM usuarios_user"
    usuarios = User.objects.raw(raw_query)

    mensaje = "<h1>Lista de usuarios</h1>"
    mensaje += "<p>Aquí podrás ver la lista de usuarios</p>"
    mensaje += "<ul>"
    for usuario in usuarios:
        mensaje += f"<li>{usuario.name} ({usuario.email})</li>"
    mensaje += "</ul>"
    mensaje += f"<p>Total de usuarios: {len(usuarios)}</p>"
    return HttpResponse(mensaje)

def listar_usuarios_join_direccion(request):
    direcciones = Address.objects.select_related('user').all()
    print(direcciones)
    mensaje = "<h1>Lista de usuarios</h1>"
    mensaje += "<p>Aquí podrás ver la lista de usuarios</p>"
    mensaje += "<ul>"
    for direccion in direcciones:
        mensaje += f"<li>{direccion.user.name} ({direccion.user.email}) - {direccion.address} - {direccion.city} - {direccion.state} - {direccion.zip_code}</li>"
    mensaje += "</ul>"
    mensaje += f"<p>Total de usuarios: {direcciones.count()}</p>"
    return HttpResponse(mensaje)

def listar_usuarios_join_sql_direccion(request):

    raw_query = "SELECT * FROM usuarios_user u INNER JOIN usuarios_address a ON u.id = a.user_id"
    usuarios = User.objects.raw(raw_query)
    mensaje = "<h1>Lista de usuarios</h1>"
    mensaje += "<p>Aquí podrás ver la lista de usuarios</p>"
    mensaje += "<ul>"
    for usuario in usuarios:
        mensaje += f"<li>{usuario.name} ({usuario.email}) - {usuario.address} - {usuario.city} - {usuario.state} - {usuario.zip_code}</li>"
    mensaje += "</ul>"
    mensaje += f"<p>Total de usuarios: {len(usuarios)}</p>"
    return HttpResponse(mensaje)

def registrar_usuario(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            User.objects.create(
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                age=form.cleaned_data['age']
            )
            return redirect('usuarios:listar_usuarios_template')
    else:
        form = RegistroUsuarioForm()
    return render(request, 'registrar_usuario.html', {'form': form})    

def registrar_usuario_formulario(request):
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('usuarios:listar_usuarios_template')
    else:
        form = UsuarioForm()
    return render(request, 'registrar_usuario.html', {'form': form})    

def generar_excel(usuarios):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = 'Usuarios'
    # Corregir headers
    sheet.cell(row=1, column=1, value='Nombre')
    sheet.cell(row=1, column=2, value='Email')
    sheet.cell(row=1, column=3, value='Edad')
    sheet.cell(row=1, column=4, value='Fecha de Registro')
    sheet.cell(row=1, column=5, value='Activo')
    
    # Agregar datos
    for i, usuario in enumerate(usuarios):
        sheet.cell(row=i+2, column=1, value=usuario.name)
        sheet.cell(row=i+2, column=2, value=usuario.email)
        sheet.cell(row=i+2, column=3, value=usuario.age)
        sheet.cell(row=i+2, column=4, value=usuario.registration_date.strftime('%d/%m/%Y'))
        sheet.cell(row=i+2, column=5, value='Sí' if usuario.active else 'No')
    return workbook

def exportar_usuarios_excel(request):
    usuarios = User.objects.all()
    workbook = generar_excel(usuarios)
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    response['Content-Disposition'] = f'attachment; filename="usuarios_{timestamp}.xlsx"'
    workbook.save(response)
    
    return response

def exportar_perfil_usuario_pdf(request, id):
    usuario = User.objects.get(id=id)
    
    # Renderizar el template HTML para PDF
    html_string = render_to_string('usuario_pdf.html', {
        'usuario': usuario,
        'fecha_generacion': datetime.now()
    })
    
    # Ruta al archivo CSS
    css_path = os.path.join(
        os.path.dirname(__file__), 
        'static', 'usuarios', 'css', 'pdf.css'
    )
    
    # Generar PDF con CSS externo
    html = HTML(string=html_string, base_url=request.build_absolute_uri())
    css = CSS(filename=css_path)
    pdf = html.write_pdf(stylesheets=[css])
    
    # Respuesta HTTP
    response = HttpResponse(pdf, content_type='application/pdf')
    filename = f'perfil_{usuario.name.replace(" ", "_")}_{datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf'
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    
    return response

def procesar_archivo_excel(archivo):
    """Procesa un archivo Excel y extrae los datos de usuarios"""
    try:
        workbook = load_workbook(archivo)
        sheet = workbook.active
        
        usuarios_data = []
        
        # Obtener headers (primera fila)
        headers = [cell.value for cell in sheet[1]]
        
        # Procesar cada fila de datos (desde la fila 2)
        for row in sheet.iter_rows(min_row=2, values_only=True):
            if any(row):  # Solo procesar filas que no están vacías
                usuario_data = {}
                for i, value in enumerate(row):
                    if i < len(headers) and headers[i]:
                        header = headers[i].lower().strip()
                        if 'nombre' in header or 'name' in header:
                            usuario_data['name'] = str(value) if value else ''
                        elif 'email' in header or 'correo' in header:
                            usuario_data['email'] = str(value) if value else ''
                        elif 'edad' in header or 'age' in header:
                            usuario_data['age'] = int(value) if value and str(value).isdigit() else None
                        elif 'activo' in header or 'active' in header:
                            # Convertir valores como "Sí", "Si", "YES", "1", True a boolean
                            if isinstance(value, bool):
                                usuario_data['active'] = value
                            elif isinstance(value, str):
                                usuario_data['active'] = value.lower() in ['sí', 'si', 'yes', 'true', '1']
                            elif isinstance(value, (int, float)):
                                usuario_data['active'] = bool(value)
                            else:
                                usuario_data['active'] = True
                
                # Validar que tenga al menos nombre y email
                if usuario_data.get('name') and usuario_data.get('email'):
                    usuarios_data.append(usuario_data)
        
        return usuarios_data
    
    except Exception as e:
        raise ValueError(f"Error al procesar el archivo Excel: {str(e)}")

def importar_usuarios_excel(request):
    if request.method == 'POST':
        form = ImportarUsuariosForm(request.POST, request.FILES)
        if form.is_valid():
            archivo = form.cleaned_data['usuarios']
            
            try:
                # Procesar el archivo Excel
                usuarios_data = procesar_archivo_excel(archivo)
                
                usuarios_creados = 0
                usuarios_saltados = 0
                
                for usuario_data in usuarios_data:
                    try:
                        # Verificar si el email ya existe
                        if User.objects.filter(email=usuario_data['email']).exists():
                            usuarios_saltados += 1
                            continue
                        
                        # Crear el usuario
                        User.objects.create(
                            name=usuario_data['name'],
                            email=usuario_data['email'],
                            age=usuario_data.get('age'),
                            active=usuario_data.get('active', True)
                        )
                        usuarios_creados += 1
                        
                    except Exception as e:
                        messages.error(request, f"Error al crear usuario {usuario_data.get('name', 'Sin nombre')}: {str(e)}")
                        continue
                
                # Mensajes de resultado
                if usuarios_creados > 0:
                    messages.success(request, f"✅ {usuarios_creados} usuario(s) importado(s) exitosamente.")
                
                if usuarios_saltados > 0:
                    messages.warning(request, f"⚠️ {usuarios_saltados} usuario(s) saltado(s) por email duplicado.")
                
                if usuarios_creados == 0 and usuarios_saltados == 0:
                    messages.warning(request, "No se encontraron usuarios válidos para importar.")
                
                return redirect('usuarios:listar_usuarios_template')
                
            except ValueError as e:
                messages.error(request, str(e))
            except Exception as e:
                messages.error(request, f"Error inesperado: {str(e)}")
    else:
        form = ImportarUsuariosForm()
    
    return render(request, 'importar_usuarios.html', {'form': form})