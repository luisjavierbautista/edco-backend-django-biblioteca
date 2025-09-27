# Sistema de CSS Moderno para Usuarios

Este directorio contiene el sistema de estilos moderno y responsive para el módulo de usuarios de la Biblioteca Virtual.

## 📁 Estructura de Archivos

```
usuarios/static/usuarios/
├── css/
│   ├── styles.css      # Estilos principales y sistema de diseño
│   └── components.css  # Componentes adicionales y utilidades
└── README.md          # Esta documentación
```

## 🎨 Características del Diseño

### ✨ Moderno y Profesional
- **Variables CSS**: Sistema completo de variables CSS para colores, tipografía, espaciado
- **Gradientes**: Uso de gradientes modernos en botones y elementos principales
- **Sombras**: Sistema de sombras coherente para dar profundidad
- **Tipografía**: Fuente Inter de Google Fonts para una apariencia moderna

### 📱 Totalmente Responsive
- **Mobile First**: Diseño optimizado para dispositivos móviles
- **Breakpoints**: 
  - Tablets: `768px`
  - Móviles: `480px`
  - Móviles pequeños: `320px`
- **Grid Adaptativo**: Las cards se reorganizan automáticamente según el tamaño de pantalla

### 🎭 Animaciones y Transiciones
- **Micro-animaciones**: Efectos sutiles en hover y focus
- **Animaciones de entrada**: FadeIn y FadeInUp para elementos
- **Transiciones suaves**: En botones, enlaces y elementos interactivos

### 🎯 Componentes Incluidos

#### Navegación
- Header con gradiente y efectos de hover
- Enlaces con animaciones de ondas
- Iconos emojis para mejor UX

#### Formularios
- Campos con diseño moderno y estados de focus
- Validación visual con alertas coloridas
- Botones con efectos 3D y hover

#### Cards de Usuario
- Diseño tipo card con sombras
- Avatares circulares con iniciales
- Información organizada jerárquicamente
- Efectos hover con elevación

#### Utilidades
- Sistema de espaciado consistente
- Clases de texto y alineación
- Componentes preparados para futuras funcionalidades

## 🌈 Paleta de Colores

### Colores Principales
- **Primary**: `#3b82f6` (Azul moderno)
- **Secondary**: `#f8fafc` (Gris claro)
- **Accent**: `#10b981` (Verde esmeralda)

### Colores de Estado
- **Success**: `#10b981` (Verde)
- **Warning**: `#f59e0b` (Naranja)
- **Error**: `#ef4444` (Rojo)
- **Info**: `#3b82f6` (Azul)

### Colores de Texto
- **Primary**: `#1e293b` (Gris oscuro)
- **Secondary**: `#64748b` (Gris medio)
- **Light**: `#94a3b8` (Gris claro)

## 📐 Sistema de Espaciado

```css
--spacing-xs: 0.25rem   (4px)
--spacing-sm: 0.5rem    (8px)
--spacing-md: 1rem      (16px)
--spacing-lg: 1.5rem    (24px)
--spacing-xl: 2rem      (32px)
--spacing-2xl: 3rem     (48px)
```

## 🔧 Cómo Usar

### En Templates Django
1. Asegúrate de cargar los archivos estáticos:
   ```django
   {% load static %}
   ```

2. Incluye los CSS en el head:
   ```html
   <link rel="stylesheet" href="{% static 'usuarios/css/styles.css' %}">
   <link rel="stylesheet" href="{% static 'usuarios/css/components.css' %}">
   ```

### Clases Principales

#### Contenedores
- `.form-container` - Para formularios
- `.content-container` - Para contenido general
- `.users-grid` - Grid de usuarios
- `.user-card` - Cards individuales

#### Botones
- `.btn` - Botón base
- `.btn-primary` - Botón principal
- `.btn-secondary` - Botón secundario
- `.btn-success` - Botón de éxito
- `.btn-block` - Botón de ancho completo

#### Utilidades
- `.text-center` - Texto centrado
- `.animate-fade-in` - Animación de entrada
- `.animate-fade-in-up` - Animación de entrada desde abajo

## 🌙 Soporte para Modo Oscuro

El sistema incluye soporte básico para modo oscuro usando `prefers-color-scheme: dark`. Los colores se adaptan automáticamente según las preferencias del sistema del usuario.

## 🔮 Futuras Mejoras

El sistema está preparado para:
- Modales y overlays
- Skeleton loading
- Paginación
- Búsqueda en tiempo real
- Tooltips
- Floating action buttons
- Breadcrumbs
- Tablas responsivas

## 📱 Compatibilidad

- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+
- ✅ iOS Safari 14+
- ✅ Android Chrome 90+

## 🎨 Personalización

Para personalizar los colores o espaciado, modifica las variables CSS en el archivo `styles.css`:

```css
:root {
  --primary-color: #tu-color-aqui;
  --spacing-md: tu-espaciado-aqui;
  /* ... más variables */
}
```

## 📚 Recursos Utilizados

- **Fuente**: [Inter de Google Fonts](https://fonts.google.com/specimen/Inter)
- **Metodología**: Mobile-first responsive design
- **Compatibilidad**: CSS Grid, Flexbox, Custom Properties
- **Iconos**: Emojis Unicode para máxima compatibilidad
