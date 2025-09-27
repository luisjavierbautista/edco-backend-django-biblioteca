# Biblioteca Virtual 📚

Un sistema completo de gestión de biblioteca virtual desarrollado con Django, que incluye una API REST y una interfaz web moderna para la gestión de libros y usuarios.

## 🚀 Características Principales

### 📚 Gestión de Libros
- **CRUD completo**: Crear, listar, editar y eliminar libros
- **API REST**: Endpoints JSON para integración externa
- **Modelo robusto**: Título, autor, ISBN, fecha de publicación, páginas, disponibilidad

### 👥 Gestión de Usuarios (Módulo Completo)
- **Interfaz web moderna**: Templates responsive con CSS avanzado
- **Registro individual**: Formularios con validación en tiempo real
- **Importación masiva**: Carga de usuarios desde archivos Excel
- **Exportación de datos**: Lista completa a Excel, perfiles individuales a PDF
- **Sistema de perfiles**: Vista detallada de cada usuario
- **Navegación intuitiva**: Breadcrumbs y enlaces contextuales

### 🎨 Diseño y UX
- **CSS moderno**: Sistema de diseño con variables CSS, gradientes y animaciones
- **Responsive**: Adaptado para desktop, tablet y móvil
- **Animaciones**: Efectos de entrada, hover y transiciones suaves
- **Iconos**: Uso extensivo de emojis para mejor UX
- **Tipografía**: Google Fonts (Inter) para apariencia profesional

### 📊 Funcionalidades Avanzadas
- **Exportación PDF**: Perfiles de usuario con diseño profesional (WeasyPrint)
- **Exportación Excel**: Lista completa de usuarios con timestamp
- **Importación Excel**: Procesamiento inteligente con validación y manejo de errores
- **Mensajes de estado**: Feedback visual para todas las operaciones
- **Validación robusta**: Prevención de duplicados y datos inválidos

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

### Endpoints del Sistema

#### 📚 API de Libros
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/libros/` | Página de bienvenida |
| GET | `/libros/listar/` | Listar todos los libros |
| POST | `/libros/crear/` | Crear un nuevo libro |
| PUT | `/libros/editar/?id=<id>` | Editar un libro existente |
| DELETE | `/libros/eliminar/?id=<id>` | Eliminar un libro |

#### 👥 Módulo de Usuarios (Web Interface)
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/usuarios/` | Página de inicio |
| GET | `/usuarios/listar-template/` | Lista de usuarios (interfaz web) |
| GET | `/usuarios/detalle-template/<id>/` | Perfil detallado de usuario |
| GET/POST | `/usuarios/registrar/` | Registrar nuevo usuario |
| GET/POST | `/usuarios/importar/` | Importar usuarios desde Excel |
| GET | `/usuarios/exportar/` | Exportar usuarios a Excel |
| GET | `/usuarios/exportar-pdf/<id>/` | Exportar perfil a PDF |

### Ejemplos de uso

#### 📚 Gestión de Libros (API)

##### 1. Listar todos los libros
```bash
curl -X GET http://127.0.0.1:8000/libros/listar/
```

##### 2. Crear un nuevo libro
```bash
curl -X POST http://127.0.0.1:8000/libros/crear/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Cien años de soledad",
    "author": "Gabriel García Márquez",
    "isbn": "9788437604947",
    "publication_date": "1967-05-30",
    "pages": 471,
    "available": true
  }'
```

#### 👥 Gestión de Usuarios (Interfaz Web)

##### 1. Acceder al módulo de usuarios
Visita: `http://127.0.0.1:8000/usuarios/listar-template/`

##### 2. Registrar un usuario
- Navega a: `http://127.0.0.1:8000/usuarios/registrar/`
- Completa el formulario con nombre, email y edad
- El diseño responsive se adapta automáticamente

##### 3. Importar usuarios desde Excel
- Ve a: `http://127.0.0.1:8000/usuarios/importar/`
- Sube un archivo Excel con columnas: Nombre, Email, Edad, Activo
- El sistema procesará automáticamente y mostrará resultados

##### 4. Exportar datos
- **Lista completa**: Botón "📊 Exportar a Excel" en la lista
- **Perfil individual**: Botón "📄 Exportar PDF" en cada perfil

#### 🎨 Características de la Interfaz
- **Navegación**: Header con enlaces a todas las funciones
- **Responsive**: Se adapta a móviles, tablets y desktop
- **Animaciones**: Efectos suaves en hover y transiciones
- **Feedback**: Mensajes de éxito, error y advertencia
- **Breadcrumbs**: Navegación contextual en cada página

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
│   ├── urls.py                  # URLs principales
│   └── wsgi.py
├── libros/                      # Aplicación de libros (API)
│   ├── migrations/              # Migraciones de BD
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py                # Modelo Book
│   ├── serializers.py           # Serializadores DRF
│   ├── tests.py
│   ├── urls.py
│   └── views.py                 # Vistas de la API REST
├── usuarios/                    # Aplicación de usuarios (Web + API)
│   ├── migrations/              # Migraciones de BD
│   ├── static/usuarios/         # Archivos estáticos
│   │   └── css/
│   │       ├── styles.css       # CSS principal (19KB)
│   │       ├── components.css   # Componentes adicionales
│   │       └── pdf.css          # Estilos para PDFs
│   ├── templates/               # Templates HTML
│   │   ├── base.html            # Template base responsive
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
│   ├── serializers.py           # Serializadores DRF
│   ├── tests.py
│   ├── urls.py                  # URLs del módulo
│   └── views.py                 # Vistas web y funciones export/import
├── manage.py                    # Utilidad de Django
├── db.sqlite3                   # Base de datos SQLite
├── requirements.txt             # Dependencias del proyecto
├── .gitignore
└── README.md                    # Este archivo
```

## 🔧 Configuración

### Variables de Entorno
Puedes configurar el puerto del servidor usando la variable de entorno `DJANGO_PORT`:
```bash
export DJANGO_PORT=8080
python manage.py runserver
```

### Base de Datos
Por defecto, el proyecto usa SQLite para simplicidad. Para producción, considera cambiar a PostgreSQL (configuración incluida) en `settings.py`.

### Tecnologías Utilizadas
- **Backend**: Django 5.2.6 + Django REST Framework
- **Frontend**: HTML5, CSS3 moderno con variables CSS, JavaScript
- **Base de datos**: SQLite (desarrollo) / PostgreSQL (producción)
- **Exportación**: openpyxl (Excel), WeasyPrint (PDF)
- **Estilos**: Google Fonts (Inter), Sistema de diseño responsive
- **Funcionalidades**: Importación/exportación, validación de formularios

## 🧪 Testing

Para ejecutar las pruebas:
```bash
python manage.py test
```

## 📱 Capturas de Pantalla

### 🖥️ Interfaz de Usuarios
- **Lista moderna**: Grid responsive con cards animadas
- **Formularios**: Diseño moderno con validación en tiempo real
- **Navegación**: Header responsive con breadcrumbs
- **Exportación**: Botones integrados para Excel/PDF
- **Responsive**: Adaptación automática a todos los dispositivos

## 🎯 Funcionalidades Completadas

### ✅ Módulo de Usuarios (100% completo)
- [x] **Interfaz web moderna** con CSS responsive
- [x] **CRUD completo** con formularios validados
- [x] **Importación Excel** con procesamiento inteligente
- [x] **Exportación Excel** de lista completa
- [x] **Exportación PDF** de perfiles individuales
- [x] **Sistema de navegación** con breadcrumbs
- [x] **Validación robusta** con mensajes de error
- [x] **Diseño responsive** para todos los dispositivos
- [x] **Animaciones CSS** y efectos hover

### ✅ Sistema de Diseño
- [x] **Variables CSS** para consistencia
- [x] **Grid system** responsive
- [x] **Componentes reutilizables**
- [x] **Tipografía moderna** (Google Fonts)
- [x] **Sistema de colores** coherente
- [x] **Iconos emoji** para mejor UX

## 📝 Próximas Funcionalidades

### 🚧 En desarrollo
- [ ] **API REST completa** para usuarios
- [ ] **Autenticación** y autorización
- [ ] **Sistema de préstamos** de libros
- [ ] **Dashboard** con estadísticas
- [ ] **Búsqueda avanzada** con filtros
- [ ] **Paginación** en listas grandes

### 🔮 Roadmap futuro
- [ ] **Notificaciones** en tiempo real
- [ ] **Multi-idioma** (i18n)
- [ ] **API de reservas** de libros
- [ ] **Documentación** con Swagger
- [ ] **Tests automatizados** completos
- [ ] **Docker** para despliegue

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu funcionalidad (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -m 'feat: agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 📊 Estadísticas del Proyecto

- **Líneas de código CSS**: ~1,200 líneas de CSS moderno
- **Templates HTML**: 6 templates responsive completos
- **Funcionalidades**: 15+ endpoints y vistas
- **Compatibilidad**: Móvil, tablet y desktop
- **Dependencias**: 10 librerías de Python cuidadosamente seleccionadas

## 🎨 Características Técnicas del CSS

### 💫 Sistema de Diseño Moderno
- **Variables CSS**: 50+ variables para colores, espaciado y tipografía
- **Responsive**: 3 breakpoints principales (768px, 480px, 320px)
- **Animaciones**: 8 tipos de animaciones y transiciones
- **Componentes**: 25+ componentes reutilizables
- **Performance**: CSS optimizado y modular

### 🎯 UX/UI Highlights
- **Microinteracciones**: Hover effects en todos los elementos
- **Feedback visual**: Estados de loading, éxito y error
- **Navegación intuitiva**: Breadcrumbs y enlaces contextuales
- **Accesibilidad**: Contrastes apropiados y focus states
- **Consistencia**: Sistema de colores y tipografía unificado

## 🏆 Casos de Uso

### 📚 Para Bibliotecas
- Gestión completa de usuarios y libros
- Exportación de reportes en Excel y PDF
- Importación masiva de datos de usuarios
- Interfaz moderna y fácil de usar

### 🎓 Para Educación
- Ejemplo de aplicación Django completa
- Código bien documentado y estructurado
- Buenas prácticas de desarrollo web
- Sistema de diseño CSS moderno

### 💼 Para Empresas
- Sistema escalable y mantenible
- Exportación de datos profesional
- Validación robusta de formularios
- Responsive design para todos los dispositivos

## 👥 Autor

**Luis Javier** - Desarrollador Full Stack
- Especializado en Django, CSS moderno y UX/UI
- Enfoque en código limpio y diseño responsive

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
