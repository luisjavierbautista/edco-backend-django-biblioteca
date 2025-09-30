# Libros App - Static Files

## Tema Visual

Esta aplicación de libros utiliza un esquema de colores diferenciado del módulo de usuarios para mantener la coherencia visual pero permitir distinción entre funcionalidades.

### Esquema de Colores

#### Colores Principales (Tema Libros)
- **Primary Color**: `#ea580c` (Naranja intenso)
- **Primary Dark**: `#c2410c` (Naranja oscuro)
- **Primary Light**: `#fed7aa` (Naranja claro)
- **Secondary Color**: `#fef7ed` (Crema)
- **Accent Color**: `#dc2626` (Rojo)
- **Accent Dark**: `#b91c1c` (Rojo oscuro)

#### Comparación con Usuarios
| Elemento | Usuarios (Azul/Teal) | Libros (Naranja/Rojo) |
|----------|---------------------|----------------------|
| Primary | `#3b82f6` | `#ea580c` |
| Accent | `#10b981` | `#dc2626` |
| Background | `#f8fafc` | `#fef7ed` |
| Tema | Tecnológico/Digital | Cálido/Académico |

### Componentes Específicos

#### Libros
- **Book Card**: Tarjetas de libros con portada simulada
- **Book Cover**: Representación visual de portadas
- **Book Detail**: Vista detallada con metadata
- **Book Rating**: Sistema de calificación con estrellas
- **Category Tags**: Etiquetas de categorías

#### Navegación
- 📚 Lista de Libros
- ➕ Crear Libro  
- 🔍 Buscar Libros

### Iconografía
- 📚 Libros/Biblioteca
- 📖 Crear/Editar
- 🔍 Buscar
- ⭐ Calificaciones
- 📋 Listas

### Estructura de Archivos
```
libros/static/libros/
├── css/
│   ├── styles.css      # Estilos principales con tema naranja
│   └── components.css  # Componentes específicos de libros
└── README.md          # Este archivo
```

### Uso
Los archivos CSS mantienen la misma estructura que el módulo de usuarios pero con:
- Paleta de colores cálida (naranjas/rojos vs azules/teales)
- Componentes específicos para gestión de libros
- Iconografía relacionada con bibliotecas y lectura
- Mantenimiento de la usabilidad y accesibilidad

### Responsive Design
El tema mantiene el comportamiento responsive del diseño base con breakpoints en:
- Desktop: > 768px
- Tablet: 768px - 481px  
- Mobile: ≤ 480px
- Small Mobile: ≤ 320px
