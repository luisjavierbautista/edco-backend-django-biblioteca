from django.urls import path
from usuarios.views import inicio_usuarios
from usuarios.views import listar_usuarios_http
from usuarios.views import dar_detalle_usuario_http
from usuarios.views import listar_usuarios_template
from usuarios.views import VistaListarUsuarios
from usuarios.views import listar_usuarios_sql
from usuarios.views import listar_usuarios_join_direccion
from usuarios.views import listar_usuarios_join_sql_direccion
from usuarios.views import registrar_usuario
from usuarios.views import registrar_usuario_formulario
from usuarios.views import dar_detalle_usuario_template
from usuarios.views import exportar_usuarios_excel, exportar_perfil_usuario_pdf, importar_usuarios_excel

app_name = 'usuarios'

urlpatterns = [
    path('', inicio_usuarios, name='inicio_usuarios'),
    path('listar/', listar_usuarios_http, name='listar_usuarios_http'),
    path('detalle/<int:id>/', dar_detalle_usuario_http, name='dar_detalle_usuario_http'),
    path('detalle-template/<int:id>/', dar_detalle_usuario_template, name='dar_detalle_usuario_template'),
    path('listar-template/', listar_usuarios_template, name='listar_usuarios_template'),
    path('listar-vista/', VistaListarUsuarios.as_view(), name='listar_usuarios_vista'),
    path('listar-usuarios-sql/', listar_usuarios_sql, name='listar_usuarios_sql'),
    path('listar-usuarios-join-direccion/', listar_usuarios_join_direccion, name='listar_usuarios_join_direccion'),
    path('listar-usuarios-join-sql-direccion/', listar_usuarios_join_sql_direccion, name='listar_usuarios_join_sql_direccion'),
    path('registrar/', registrar_usuario, name='registrar_usuario'),
    path('registrar-formulario/', registrar_usuario_formulario, name='registrar_usuario_formulario'),
    path('exportar/', exportar_usuarios_excel, name='exportar_usuarios_excel'),
    path('exportar-pdf/<int:id>/', exportar_perfil_usuario_pdf, name='exportar_perfil_usuario_pdf'),
    path('importar/', importar_usuarios_excel, name='importar_usuarios_excel'),
]