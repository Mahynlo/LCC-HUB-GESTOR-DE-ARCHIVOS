# 📚 Documentación del Proyecto - Gestor de Archivos LCC HUB

Bienvenido a la documentación completa del **Gestor de Archivos LCC HUB**. Esta carpeta contiene toda la documentación técnica, arquitectónica y de desarrollo del proyecto.

## 📑 Índice de Documentación

### 🏗️ Arquitectura General

**[ARQUITECTURA_GENERAL.md](ARQUITECTURA_GENERAL.md)**
- Visión general del sistema
- Patrones de diseño implementados
- Estructura de datos
- Flujo de datos
- Tecnologías utilizadas
- Diagrama de arquitectura completo

### 🎨 Módulo de Interfaz de Usuario

**[MODULO_UI.md](MODULO_UI.md)**
- Componentes de la interfaz
- Arquitectura de UI
- Tabs y navegación
- Gestión de estado
- Estilos y temas
- Componentes reutilizables
- Manejo de eventos

### 🎛️ Módulo de Handlers (Control)

**[MODULO_HANDLERS.md](MODULO_HANDLERS.md)**
- Capa de control de la aplicación
- Handlers de operaciones básicas
- Handlers de extracción
- Patrones de implementación
- Integración con otros módulos
- Validaciones y manejo de errores

### ⚙️ Módulos Core (Lógica de Negocio)

**[MODULOS_CORE.md](MODULOS_CORE.md)**
- ordenar_columnas.py
- limpiador.py
- comparador.py
- extractor.py
- Algoritmos y procesamiento
- Flujo de datos entre módulos

### 🔧 Módulo de Utilidades

**[MODULO_UTILS.md](MODULO_UTILS.md)**
- file_reader.py (Lectura/escritura)
- database.py (SQLite)
- storage.py (Almacenamiento local)
- paths.py (Gestión de rutas)
- notificaciones.py (Alertas)
- Servicios compartidos

---

## 🗺️ Mapa de Navegación

```
📚 docs/
│
├── 📄 README.md (este archivo)
│   └── Índice y guía de navegación
│
├── 🏗️ ARQUITECTURA_GENERAL.md
│   └── Visión global del sistema
│
├── 🎨 MODULO_UI.md
│   ├── columna_izquierda.py
│   ├── tabs.py
│   ├── tab_buscador.py
│   ├── tab_extractor.py
│   └── tab_cargar_oficiales.py
│
├── 🎛️ MODULO_HANDLERS.md
│   ├── operaciones_basicas.py
│   └── extraccion.py
│
├── ⚙️ MODULOS_CORE.md
│   ├── ordenar_columnas.py
│   ├── limpiador.py
│   ├── comparador.py
│   └── extractor.py
│
└── 🔧 MODULO_UTILS.md
    ├── file_reader.py
    ├── database.py
    ├── storage.py
    ├── paths.py
    └── notificaciones.py
```

---

## 🚀 Guía Rápida de Inicio

### Para Desarrolladores Nuevos

1. **Empieza aquí**: [ARQUITECTURA_GENERAL.md](ARQUITECTURA_GENERAL.md)
   - Comprende la estructura general
   - Entiende los patrones de diseño
   - Familiarízate con el flujo de datos

2. **Explora la UI**: [MODULO_UI.md](MODULO_UI.md)
   - Cómo se construyen los componentes
   - Sistema de tabs y navegación
   - Gestión de eventos

3. **Entiende el control**: [MODULO_HANDLERS.md](MODULO_HANDLERS.md)
   - Cómo se manejan los eventos de usuario
   - Validaciones y flujo de control
   - Integración entre capas

4. **Profundiza en la lógica**: [MODULOS_CORE.md](MODULOS_CORE.md)
   - Algoritmos de procesamiento
   - Operaciones de datos
   - Funciones principales

5. **Conoce las utilidades**: [MODULO_UTILS.md](MODULO_UTILS.md)
   - Servicios compartidos
   - Manejo de archivos y BD
   - Funciones auxiliares

### Para Mantenimiento

Si necesitas:
- **Agregar nueva funcionalidad**: Ver [ARQUITECTURA_GENERAL.md](ARQUITECTURA_GENERAL.md) → Sección "Extensiones"
- **Modificar UI**: Ver [MODULO_UI.md](MODULO_UI.md)
- **Cambiar lógica de negocio**: Ver [MODULOS_CORE.md](MODULOS_CORE.md)
- **Agregar validaciones**: Ver [MODULO_HANDLERS.md](MODULO_HANDLERS.md)
- **Modificar persistencia**: Ver [MODULO_UTILS.md](MODULO_UTILS.md) → database.py / storage.py

### Para Debugging

Consulta estas secciones:
- **Errores de UI**: [MODULO_UI.md](MODULO_UI.md) → Sección "Manejo de Eventos"
- **Errores de lógica**: [MODULOS_CORE.md](MODULOS_CORE.md) → Sección "Testing"
- **Errores de archivos**: [MODULO_UTILS.md](MODULO_UTILS.md) → file_reader.py
- **Errores de BD**: [MODULO_UTILS.md](MODULO_UTILS.md) → database.py

---

## 📊 Diagramas Principales

### Arquitectura en Capas

```
┌─────────────────────────────────────────────┐
│         CAPA DE PRESENTACIÓN                │
│              (Flet UI)                      │
│  ┌─────────────────────────────────────┐   │
│  │  main.py + ui/                      │   │
│  └─────────────────────────────────────┘   │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│         CAPA DE CONTROL                     │
│           (Handlers)                        │
│  ┌─────────────────────────────────────┐   │
│  │  handlers/                          │   │
│  └─────────────────────────────────────┘   │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│       CAPA DE LÓGICA DE NEGOCIO             │
│            (Core Modules)                   │
│  ┌─────────────────────────────────────┐   │
│  │  ordenar_columnas, limpiador, etc.  │   │
│  └─────────────────────────────────────┘   │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│         CAPA DE UTILIDADES                  │
│        (Utils & Services)                   │
│  ┌─────────────────────────────────────┐   │
│  │  utils/                             │   │
│  └─────────────────────────────────────┘   │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│       CAPA DE PERSISTENCIA                  │
│    (SQLite, Files, Storage)                 │
└─────────────────────────────────────────────┘
```

### Flujo de Datos

```
Usuario Interactúa
       │
       ▼
    UI Event
       │
       ▼
    Handler
       │
       ├──→ Validación
       │
       ├──→ Lógica Core
       │       │
       │       ├──→ Utils
       │       │     └──→ Persistencia
       │       │
       │       └──→ Resultado
       │
       └──→ Actualización UI
```

---

## 🎯 Conceptos Clave

### Patrones de Diseño

- **MVC**: Separación de presentación, control y modelo
- **Repository**: Abstracción del acceso a datos
- **Factory**: Creación de componentes mediante funciones factory
- **Strategy**: Múltiples estrategias de lectura/procesamiento
- **Observer**: Callbacks para actualización de UI

### Principios SOLID

- **Single Responsibility**: Cada módulo tiene una responsabilidad específica
- **Open/Closed**: Extensible sin modificar código existente
- **Liskov Substitution**: Funciones intercambiables
- **Interface Segregation**: Interfaces mínimas y específicas
- **Dependency Inversion**: Depender de abstracciones, no implementaciones

### Convenciones de Código

- **Nombres de funciones**: `snake_case`
- **Nombres de clases**: `PascalCase`
- **Constantes**: `UPPER_SNAKE_CASE`
- **Archivos**: `snake_case.py`
- **Documentación**: Docstrings en español

---

## 📖 Glosario de Términos

### Términos del Dominio

- **LCC HUB**: Sistema de gestión de alumnos
- **Expediente**: Identificador único del alumno
- **Materias**: Asignaturas cursadas por el alumno
- **Autorización/Firma**: Permiso o aprobación en el sistema
- **Estructura**: Formato de columnas y tipos de datos
- **Limpieza**: Normalización de datos (eliminar comas, etc.)

### Términos Técnicos

- **Handler**: Función que maneja eventos de usuario
- **Core**: Módulos con lógica de negocio central
- **Utils**: Utilidades y servicios compartidos
- **Storage**: Almacenamiento persistente
- **Callback**: Función que se ejecuta después de una operación
- **DataFrame**: Estructura de datos tabular de pandas
- **Client Storage**: Almacenamiento local del navegador/app

---

## 🔍 Búsqueda Rápida

### ¿Dónde encuentro...?

**Funcionalidad de ordenar columnas**
- Lógica: [MODULOS_CORE.md](MODULOS_CORE.md) → ordenar_columnas.py
- UI: [MODULO_UI.md](MODULO_UI.md) → tab_extractor.py
- Handler: [MODULO_HANDLERS.md](MODULO_HANDLERS.md) → crear_handler_ordenar_moderno()

**Funcionalidad de limpiar datos**
- Lógica: [MODULOS_CORE.md](MODULOS_CORE.md) → limpiador.py
- UI: [MODULO_UI.md](MODULO_UI.md) → tab_extractor.py
- Handler: [MODULO_HANDLERS.md](MODULO_HANDLERS.md) → crear_handler_limpiar()

**Funcionalidad de comparar archivos**
- Lógica: [MODULOS_CORE.md](MODULOS_CORE.md) → comparador.py
- UI: [MODULO_UI.md](MODULO_UI.md) → tabs.py
- Handler: [MODULO_HANDLERS.md](MODULO_HANDLERS.md) → crear_handler_comparar_*()

**Funcionalidad de búsqueda de alumnos**
- Base de datos: [MODULO_UTILS.md](MODULO_UTILS.md) → database.py
- UI: [MODULO_UI.md](MODULO_UI.md) → tab_buscador.py

**Lectura de archivos CSV/Excel**
- Utilidad: [MODULO_UTILS.md](MODULO_UTILS.md) → file_reader.py

---

## 🛠️ Herramientas de Desarrollo

### IDEs Recomendados

- **Visual Studio Code**: Con extensiones de Python y Flet
- **PyCharm**: IDE completo para Python

### Dependencias Principales

```python
flet                 # Framework UI
pandas>=2.0.0        # Procesamiento de datos
openpyxl>=3.1.0      # Excel
xlrd>=2.0.1          # Excel legacy
tabulate>=0.9.0      # Formato de tablas
```

### Comandos Útiles

```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar aplicación
python main.py
# o
flet run main.py

# Compilar a ejecutable
pyinstaller main.spec
```

---

## 📝 Checklist para Nuevas Funcionalidades

- [ ] Diseñar módulo core (lógica de negocio)
- [ ] Crear handler (capa de control)
- [ ] Diseñar componentes UI
- [ ] Integrar con utils existentes
- [ ] Agregar validaciones
- [ ] Implementar manejo de errores
- [ ] Actualizar documentación
- [ ] Agregar tests unitarios
- [ ] Probar integración completa

---

## 🤝 Contribución

### Flujo de Trabajo

1. Leer documentación relevante
2. Crear rama de feature
3. Implementar cambios
4. Actualizar documentación
5. Realizar pruebas
6. Crear pull request

### Estándares de Código

- Seguir convenciones de nomenclatura
- Agregar docstrings a funciones
- Comentar código complejo
- Mantener funciones pequeñas y enfocadas
- Validar entradas de usuario
- Manejar excepciones apropiadamente

---

## 📞 Contacto y Soporte

Para preguntas sobre la documentación o el proyecto:

- **Proyecto**: Servicio Social LCC HUB
- **Institución**: Universidad Autónoma de Coahuila
- **Documentación**: Esta carpeta `/docs`

---

## 📅 Historial de Versiones

### Versión 2.0 (Diciembre 2024)
- Documentación completa de arquitectura
- Documentación de todos los módulos
- Diagramas y flujos de datos
- Ejemplos de uso
- Guías de desarrollo

### Versión 1.0
- Implementación inicial
- README básico

---

## 🔮 Roadmap Futuro

Ver [ARQUITECTURA_GENERAL.md](ARQUITECTURA_GENERAL.md) → Sección "Posibles Extensiones Futuras"

- Soporte para más formatos (JSON, XML)
- Exportación de reportes a PDF
- Gráficos y estadísticas visuales
- API REST
- Sistema de plugins
- Modo oscuro

---

**Última actualización**: Diciembre 2024  
**Mantenedor**: Equipo de Servicio Social LCC HUB

---

## 💡 Consejos de Lectura

1. **Primera vez**: Lee en orden (General → UI → Handlers → Core → Utils)
2. **Desarrollo específico**: Busca el módulo relevante en el índice
3. **Debugging**: Usa la sección "Búsqueda Rápida"
4. **Arquitectura**: Enfócate en diagramas y flujos de datos
5. **Implementación**: Revisa ejemplos de uso en cada módulo

¡Buena lectura! 📚✨
