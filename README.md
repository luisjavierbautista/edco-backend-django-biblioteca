# Biblioteca Virtual 📚

Un sistema completo de gestión de biblioteca virtual desarrollado con Django, que incluye dashboard central, gestión integral de usuarios, catálogo de libros, control de préstamos y una interfaz web moderna responsive.

## 🚀 Características Principales

### 🏠 Dashboard Central
- **Panel principal** con navegación entre módulos
- **Estadísticas en tiempo real** de usuarios, libros y préstamos
- **Identificación visual** por módulo con colores distintivos
- **Diseño responsive** con efectos de animación modernos
- **Navegación intuitiva** con enlaces directos a funciones principales

### 👥 Gestión de Usuarios (Módulo Completo)
- **Interfaz web moderna**: Templates responsive con CSS avanzado
- **CRUD completo**: Registro, listado, visualización, edición
- **Importación masiva**: Carga de usuarios desde archivos Excel
- **Exportación de datos**: Lista completa a Excel, perfiles individuales a PDF
- **Sistema de perfiles**: Vista detallada de cada usuario con breadcrumbs
- **Validación robusta**: Prevención de duplicados y datos inválidos

### 📚 Catálogo de Libros (Módulo Completo)
- **CRUD completo**: Crear, listar, editar, eliminar y buscar libros
- **API REST**: Endpoints JSON para integración externa
- **Interfaz web moderna**: Templates responsive con diseño de tarjetas
- **Búsqueda avanzada**: Filtrado por título, autor, ISBN
- **Control de disponibilidad**: Estado visual de libros disponibles/prestados
- **Navegación contextual**: Breadcrumbs y enlaces entre vistas

### 📤 Control de Préstamos (Módulo Completo)
- **Gestión integral**: Crear, listar, editar, eliminar préstamos
- **Seguimiento detallado**: Fechas de préstamo y devolución
- **Estados visuales**: Badges para préstamos activos/devueltos
- **Búsqueda avanzada**: Filtrado por libro, usuario, estado
- **Timeline de préstamos**: Historial visual de cada préstamo
- **Validación inteligente**: Control de disponibilidad de libros

### 🎨 Sistema de Diseño Unificado
- **Identidad visual por módulo**:
  - 👥 **Usuarios**: Esquema azul (`#3b82f6`)
  - 📚 **Libros**: Esquema naranja (`#ea580c`)
  - 📤 **Préstamos**: Esquema verde/teal (`#059669`)
- **CSS moderno**: Variables CSS, gradientes y animaciones
- **Responsive design**: Adaptado para desktop, tablet y móvil
- **Componentes reutilizables**: Sistema consistente en todos los módulos
- **Tipografía**: Google Fonts (Inter) para apariencia profesional

### 🔧 Funcionalidades Técnicas Avanzadas
- **Exportación PDF**: Perfiles de usuario con diseño profesional (WeasyPrint)
- **Exportación Excel**: Listas completas con timestamp
- **Importación Excel**: Procesamiento inteligente con validación
- **Mensajes de estado**: Feedback visual para todas las operaciones
- **Navegación entre módulos**: Enlaces cruzados en todas las plantillas
- **Corrección de emojis**: Display correcto en títulos H1

## 📋 Requisitos Previos

- Python 3.8+
- Django 4.2+
- pip (gestor de paquetes de Python)

## 🛠️ Instalación

1. **Clonar el repositorio**
   ```bash
   git clone <url-del-repositorio>
   cd biblioteca_virtual
   ```

2. **Crear entorno virtual** (recomendado)
   ```bash
   python -m venv venv
   source venv/bin/activate  # En Linux/Mac
   # o
   venv\Scripts\activate     # En Windows
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```
   
   O instalar manualmente:
   ```bash
   pip install django djangorestframework openpyxl weasyprint psycopg2-binary
   ```

4. **Aplicar migraciones**
   ```bash
   python manage.py migrate
   ```

5. **Crear superusuario** (opcional, para admin)
   ```bash
   python manage.py createsuperuser
   ```

## 🚀 Uso

### Iniciar el servidor de desarrollo
```bash
python manage.py runserver
```

El servidor estará disponible en `http://127.0.0.1:8000/`

### Navegación del Sistema

#### 🏠 Dashboard Principal
- **URL**: `http://127.0.0.1:8000/`
- **Descripción**: Panel central con navegación a todos los módulos
- **Características**: Estadísticas en tiempo real, enlaces directos

#### 👥 Módulo de Usuarios
| Función | URL | Descripción |
|---------|-----|-------------|
| Lista de usuarios | `/usuarios/listar-template/` | Grid moderno con tarjetas |
| Perfil de usuario | `/usuarios/detalle-template/<id>/` | Vista detallada |
| Registrar usuario | `/usuarios/registrar/` | Formulario con validación |
| Importar usuarios | `/usuarios/importar/` | Carga masiva desde Excel |
| Exportar a Excel | `/usuarios/exportar/` | Lista completa |
| Exportar PDF | `/usuarios/exportar-pdf/<id>/` | Perfil individual |

#### 📚 Módulo de Libros
| Función | URL | Descripción |
|---------|-----|-------------|
| Catálogo de libros | `/libros/list/` | Grid de tarjetas responsive |
| Detalle de libro | `/libros/detail/<id>/` | Vista completa del libro |
| Crear libro | `/libros/create/` | Formulario de creación |
| Editar libro | `/libros/update/<id>/` | Formulario de edición |
| Buscar libros | `/libros/search/` | Búsqueda avanzada |
| Eliminar libro | `/libros/delete/<id>/` | Confirmación de eliminación |

#### 📤 Módulo de Préstamos
| Función | URL | Descripción |
|---------|-----|-------------|
| Lista de préstamos | `/prestamos/list/` | Grid con estado visual |
| Detalle de préstamo | `/prestamos/detail/<id>/` | Vista completa con timeline |
| Crear préstamo | `/prestamos/create/` | Formulario de nuevo préstamo |
| Editar préstamo | `/prestamos/update/<id>/` | Formulario de edición |
| Buscar préstamos | `/prestamos/search/` | Búsqueda por criterios |
| Eliminar préstamo | `/prestamos/delete/<id>/` | Confirmación de eliminación |

## 📊 Modelos de Datos

### 📚 Libro (Book)
```python
{
    "id": "integer",
    "title": "string (máx. 200 caracteres)",
    "author": "string (máx. 100 caracteres)",
    "isbn": "string (máx. 13 caracteres)",
    "publication_date": "date (YYYY-MM-DD)",
    "pages": "integer positivo",
    "available": "boolean",
    "editorial": "string (máx. 100 caracteres)",
    "created_at": "datetime (auto)",
    "updated_at": "datetime (auto)"
}
```

### 👤 Usuario (User)
```python
{
    "id": "integer",
    "name": "string (máx. 100 caracteres)",
    "email": "string (único, validación de email)",
    "age": "integer (opcional, entre 18-120)",
    "active": "boolean (default: True)",
    "registration_date": "datetime (auto)",
    "created_at": "datetime (auto)",
    "updated_at": "datetime (auto)"
}
```

### 📤 Préstamo (BookLending)
```python
{
    "id": "integer",
    "book": "ForeignKey a Book",
    "user": "ForeignKey a User",
    "loan_date": "date (fecha de préstamo)",
    "return_date": "date (opcional, fecha de devolución)",
    "created_at": "datetime (auto)",
    "updated_at": "datetime (auto)"
}
```

### 🏠 Dirección (Address)
```python
{
    "id": "integer",
    "user": "ForeignKey a User",
    "address": "string (dirección completa)",
    "city": "string (ciudad)",
    "state": "string (estado/departamento)",
    "zip_code": "string (código postal)"
}
```

## 🗂️ Estructura del Proyecto

```
biblioteca_virtual/
├── biblioteca_virtual/          # Configuración principal del proyecto
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py              # Configuración de Django
│   ├── urls.py                  # URLs principales con dashboard
│   ├── views.py                 # Vista del dashboard principal
│   └── wsgi.py
├── templates/                   # Templates globales
│   └── dashboard.html           # Dashboard principal
├── static/                      # Archivos estáticos globales
│   └── css/
│       └── dashboard.css        # Estilos del dashboard
├── libros/                      # Aplicación de libros (Completa)
│   ├── migrations/              # Migraciones de BD
│   ├── static/libros/           # Archivos estáticos del módulo
│   │   └── css/
│   │       ├── styles.css       # CSS principal (esquema naranja)
│   │       └── components.css   # Componentes específicos
│   ├── templates/               # Templates del módulo
│   │   ├── libros/
│   │   │   └── base.html        # Template base del módulo
│   │   ├── listar_libros.html   # Lista con grid de tarjetas
│   │   ├── crear_libro.html     # Formulario de creación
│   │   ├── editar_libro.html    # Formulario de edición
│   │   ├── detalle_libro.html   # Vista detallada
│   │   └── buscar_libros.html   # Búsqueda avanzada
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py                 # Formularios Django
│   ├── models.py                # Modelo Book
│   ├── serializers.py           # Serializadores DRF
│   ├── tests.py
│   ├── urls.py                  # URLs del módulo
│   └── views.py                 # Vistas CRUD completas
├── prestamos/                   # Aplicación de préstamos (Completa)
│   ├── migrations/              # Migraciones de BD
│   ├── static/prestamos/        # Archivos estáticos del módulo
│   │   └── css/
│   │       ├── styles.css       # CSS principal (esquema verde)
│   │       └── components.css   # Componentes específicos
│   ├── templates/               # Templates del módulo
│   │   ├── prestamos/
│   │   │   └── base.html        # Template base del módulo
│   │   ├── listar_prestamos.html   # Lista con estado visual
│   │   ├── crear_prestamo.html     # Formulario de creación
│   │   ├── editar_prestamo.html    # Formulario de edición
│   │   ├── detalle_prestamo.html   # Vista detallada con timeline
│   │   └── buscar_prestamos.html   # Búsqueda avanzada
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py                 # Formularios Django
│   ├── models.py                # Modelo BookLending
│   ├── tests.py
│   ├── urls.py                  # URLs del módulo
│   └── views.py                 # Vistas CRUD completas
├── usuarios/                    # Aplicación de usuarios (Completa)
│   ├── migrations/              # Migraciones de BD
│   ├── static/usuarios/         # Archivos estáticos del módulo
│   │   └── css/
│   │       ├── styles.css       # CSS principal (esquema azul)
│   │       ├── components.css   # Componentes adicionales
│   │       └── pdf.css          # Estilos para PDFs
│   ├── templates/               # Templates del módulo
│   │   ├── usuarios/
│   │   │   └── base.html        # Template base del módulo
│   │   ├── listar_usuarios.html # Lista con grid moderno
│   │   ├── ver_usuario.html     # Perfil detallado
│   │   ├── registrar_usuario.html # Formulario de registro
│   │   ├── importar_usuarios.html # Importación Excel
│   │   └── usuario_pdf.html     # Template para PDF
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py                 # Formularios Django
│   ├── models.py                # Modelos User y Address
│   ├── tests.py
│   ├── urls.py                  # URLs del módulo
│   └── views.py                 # Vistas web y funciones export/import
├── manage.py                    # Utilidad de Django
├── db.sqlite3                   # Base de datos SQLite
├── requirements.txt             # Dependencias del proyecto
├── .gitignore
└── README.md                    # Este archivo
```

## 🎨 Sistema de Diseño

### 🌈 Paleta de Colores por Módulo
- **👥 Usuarios**: Azul (`#3b82f6`) - Confianza y profesionalismo
- **📚 Libros**: Naranja (`#ea580c`) - Creatividad y conocimiento
- **📤 Préstamos**: Verde (`#059669`) - Transacciones y movimiento

### 💫 Características del CSS
- **Variables CSS**: 60+ variables para consistencia
- **Responsive design**: 3 breakpoints principales
- **Animaciones**: 10+ tipos de transiciones y efectos
- **Componentes**: 30+ componentes reutilizables
- **Performance**: CSS optimizado y modular

### 🎯 UX/UI Highlights
- **Microinteracciones**: Hover effects en todos los elementos
- **Feedback visual**: Estados de loading, éxito y error
- **Navegación intuitiva**: Breadcrumbs y enlaces contextuales
- **Emojis corregidos**: Display natural en títulos H1
- **Consistencia**: Sistema unificado entre módulos

## 🔧 Configuración

### Variables de Entorno
```bash
export DJANGO_PORT=8080
python manage.py runserver
```

### Base de Datos
Por defecto usa SQLite. Para producción, cambiar a PostgreSQL en `settings.py`.

### Tecnologías Utilizadas
- **Backend**: Django 4.2+ + Django REST Framework
- **Frontend**: HTML5, CSS3 moderno, JavaScript
- **Base de datos**: SQLite (desarrollo) / PostgreSQL (producción)
- **Exportación**: openpyxl (Excel), WeasyPrint (PDF)
- **Estilos**: Google Fonts (Inter), Variables CSS

## 🧪 Testing

```bash
python manage.py test
```

## ✅ Funcionalidades Completadas

### 🏠 Dashboard (100% completo)
- [x] **Panel central** con navegación integrada
- [x] **Estadísticas en tiempo real** de todos los módulos
- [x] **Identificación visual** con colores por módulo
- [x] **Diseño responsive** para todos los dispositivos
- [x] **Enlaces directos** a funciones principales

### 👥 Módulo de Usuarios (100% completo)
- [x] **CRUD completo** con validación
- [x] **Importación/exportación** Excel y PDF
- [x] **Interfaz responsive** moderna
- [x] **Sistema de navegación** integrado

### 📚 Módulo de Libros (100% completo)
- [x] **CRUD completo** con formularios
- [x] **Búsqueda avanzada** con filtros
- [x] **Control de disponibilidad** visual
- [x] **API REST** para integración externa
- [x] **Interfaz responsive** con tarjetas

### 📤 Módulo de Préstamos (100% completo)
- [x] **CRUD completo** con validación
- [x] **Control de estados** (activo/devuelto)
- [x] **Búsqueda avanzada** por criterios
- [x] **Timeline visual** de préstamos
- [x] **Validación de disponibilidad** automática

### 🎨 Sistema de Diseño (100% completo)
- [x] **Identidad visual** por módulo
- [x] **Componentes reutilizables** consistentes
- [x] **Responsive design** completo
- [x] **Animaciones y efectos** modernos
- [x] **Corrección de emojis** en títulos

## 🏆 Casos de Uso

### 📚 Para Bibliotecas
- Gestión completa de usuarios, libros y préstamos
- Dashboard centralizado con estadísticas
- Exportación profesional de reportes
- Control visual del estado de préstamos

### 🎓 Para Educación
- Ejemplo completo de aplicación Django
- Código bien documentado y estructurado
- Sistema de diseño CSS moderno
- Buenas prácticas de desarrollo web

### 💼 Para Empresas
- Sistema escalable y mantenible
- Interfaz moderna y profesional
- Validación robusta de datos
- Exportación de reportes automática

## 📊 Estadísticas del Proyecto

- **Módulos**: 3 módulos completos + dashboard
- **Templates**: 20+ templates responsive
- **Líneas de CSS**: ~3,500 líneas de CSS moderno
- **Funcionalidades**: 40+ endpoints y vistas
- **Componentes**: 30+ componentes reutilizables
- **Archivos**: 41 archivos modificados/creados

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu funcionalidad (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -m 'feat: agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## 📞 Soporte

Si tienes preguntas o problemas:
- 📧 Abre un issue en el repositorio
- 💡 Consulta la documentación del código
- 🔍 Revisa los comentarios en el CSS

## 🙏 Agradecimientos

- **Django Community** por el excelente framework
- **Google Fonts** por la tipografía Inter
- **WeasyPrint** por la generación de PDFs
- **OpenPyXL** por el manejo de archivos Excel

---

*Desarrollado con ❤️ usando Django, CSS moderno y mucha atención al detalle*

**⭐ Si te gusta este proyecto, ¡dale una estrella!**

## 📈 Versiones

### v2.0.0 - Sistema Completo (Actual)
- ✅ Dashboard central con navegación integrada
- ✅ Módulo de libros completo (CRUD + búsqueda)
- ✅ Módulo de préstamos completo (CRUD + búsqueda)
- ✅ Sistema de diseño unificado con colores por módulo
- ✅ Corrección de display de emojis en títulos
- ✅ Navegación cruzada entre módulos
- ✅ Templates responsive para todos los módulos

### v1.0.0 - Base de Usuarios
- ✅ Módulo de usuarios completo
- ✅ Importación/exportación Excel y PDF
- ✅ API REST básica para libros
- ✅ Sistema de diseño CSS moderno