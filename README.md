# Biblioteca Virtual 📚

Una API REST desarrollada con Django para la gestión de una biblioteca virtual, permitiendo realizar operaciones CRUD (Crear, Leer, Actualizar, Eliminar) sobre una colección de libros.

## 🚀 Características

- **Gestión completa de libros**: Crear, listar, editar y eliminar libros
- **API REST**: Endpoints JSON para integración con frontend o aplicaciones móviles
- **Modelo de datos robusto**: Incluye título, autor, ISBN, fecha de publicación, páginas y disponibilidad
- **Base de datos SQLite**: Configuración simple para desarrollo
- **Configuración regional**: Español (España) y zona horaria de Bogotá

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
   pip install django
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

### Endpoints de la API

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/libros/` | Página de bienvenida |
| GET | `/libros/listar/` | Listar todos los libros |
| POST | `/libros/crear/` | Crear un nuevo libro |
| PUT | `/libros/editar/?id=<id>` | Editar un libro existente |
| DELETE | `/libros/eliminar/?id=<id>` | Eliminar un libro |

### Ejemplos de uso

#### 1. Listar todos los libros
```bash
curl -X GET http://127.0.0.1:8000/libros/listar/
```

#### 2. Crear un nuevo libro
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

#### 3. Editar un libro
```bash
curl -X PUT http://127.0.0.1:8000/libros/editar/?id=1 \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Cien años de soledad (Nueva edición)",
    "author": "Gabriel García Márquez",
    "isbn": "9788437604947",
    "publication_date": "1967-05-30",
    "pages": 471,
    "available": false
  }'
```

#### 4. Eliminar un libro
```bash
curl -X DELETE http://127.0.0.1:8000/libros/eliminar/?id=1
```

## 📊 Modelo de Datos

### Libro (Book)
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

## 🗂️ Estructura del Proyecto

```
biblioteca_virtual/
├── biblioteca_virtual/          # Configuración principal del proyecto
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py              # Configuración de Django
│   ├── urls.py                  # URLs principales
│   └── wsgi.py
├── libros/                      # Aplicación de libros
│   ├── migrations/              # Migraciones de base de datos
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py                # Modelo Book
│   ├── tests.py
│   └── views.py                 # Vistas de la API
├── manage.py                    # Utilidad de Django
├── db.sqlite3                   # Base de datos (excluida del git)
├── .gitignore
└── README.md
```

## 🔧 Configuración

### Variables de Entorno
Puedes configurar el puerto del servidor usando la variable de entorno `DJANGO_PORT`:
```bash
export DJANGO_PORT=8080
python manage.py runserver
```

### Base de Datos
Por defecto, el proyecto usa SQLite para simplicidad. Para producción, considera cambiar a PostgreSQL o MySQL en `settings.py`.

## 🧪 Testing

Para ejecutar las pruebas:
```bash
python manage.py test
```

## 📝 Próximas Funcionalidades

- [ ] Autenticación y autorización de usuarios
- [ ] Paginación en listado de libros
- [ ] Filtros de búsqueda por título, autor, ISBN
- [ ] Sistema de préstamos
- [ ] Documentación de API con Swagger
- [ ] Frontend web
- [ ] Validaciones adicionales

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu funcionalidad (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -m 'feat: agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 👥 Autor

**Luis Javier** - Desarrollador principal

## 📞 Soporte

Si tienes preguntas o problemas, por favor abre un issue en el repositorio.

---

*Desarrollado con ❤️ usando Django*
