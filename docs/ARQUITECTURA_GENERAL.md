# Arquitectura General - Gestor de Archivos LCC HUB

## 📋 Descripción General

Aplicación de escritorio desarrollada con **Flet** para gestionar, procesar y validar archivos CSV/Excel del sistema LCC HUB. Permite ordenar columnas, limpiar datos, comparar archivos, extraer información e incluye una gestión de alumnos autorizados con base de datos local. 

## 🏗️ Arquitectura del Sistema

```text
┌─────────────────────────────────────────────────────────────────────┐
│                         CAPA DE INICIO (APP)                         │
│                  (Configuración de Estado y Layout)                 │
├─────────────────────────────────────────────────────────────────────┤
│  main.py → Delega a:                                                 │
│  app/                                                                │
│  ├── estado.py (Gestión de almacenamiento en memoria)                │
│  └── tabs_principales.py (Ensamblaje del Layout Híbrido)             │
└─────────────────────────────────────────────────────────────────────┘
                                  │
                    ┌─────────────┴─────────────┐
                    │                           │
┌───────────────────▼──────────────┐  ┌────────▼──────────────────────┐
│      CAPA DE INTERFAZ (UI)       │  │    CAPA DE HANDLERS           │
│         (Componentes Visuales)   │  │  (Controladores Lógicos)      │
├──────────────────────────────────┤  ├───────────────────────────────┤
│  ui/                             │  │  handlers/                    │
│  ├── tabs/ (Buscador, Cargar)    │  │  ├── operaciones_basicas.py   │
│  │   └── utilidades.py           │  │  └── extraccion.py            │
│  ├── extractor/ (Secciones BD)   │  │                               │
│  └── columna_izquierda.py        │  │                               │
└──────────────────────────────────┘  └───────────────────────────────┘
                                      │
                    ┌─────────────────┴───────────────────────────────┐
                    │                                                 │
┌───────────────────▼──────────────┐  ┌────────────────────────────▼──┐
│  CAPA NÚCLEO (CORE)              │  │   CAPA DE UTILIDADES          │
│    (Procesamiento Algorítmico)   │  │   (Servicios Compartidos)     │
├──────────────────────────────────┤  ├───────────────────────────────┤
│  ├── ordenar_columnas.py         │  │  utils/                       │
│  ├── limpiador.py                │  │  ├── file_reader.py           │
│  ├── comparador.py               │  │  ├── storage.py               │
│  └── extractor.py                │  │  ├── database.py              │
│                                  │  │  └── paths.py                 │
└──────────────────────────────────┘  └───────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      CAPA DE PERSISTENCIA                            │
├─────────────────────────────────────────────────────────────────────┤
│  ├── Base de Datos (storage/data/alumnos.db)                        │
│  ├── Almacenamiento Local (Historiales de Flet)                     │
│  └── Sistema de Archivos (CSV/Excel In/Out)                         │
└─────────────────────────────────────────────────────────────────────┘
```

## 🎯 Patrones de Diseño Implementados

1. **Patrón MVC (Model-View-Controller)**:
   - *Model*: Capa Core (`ordenar_columnas.py`, `limpiador.py`).
   - *View*: Módulos visuales en `ui/`.
   - *Controller*: Módulos en `handlers/`.
2. **Patrón Factory**:
   Toda la UI y los Handlers se instancian utilizando funciones fábrica (`crear_tab_*`, `crear_handler_*`) para evitar estados estáticos congelados o variables globales.
3. **Módulos Especializados**:
   La arquitectura está modularizada en carpetas estrictas para aplicar el Principio de Responsabilidad Única. Recientemente `ui/tabs.py` y `main.py` se subdividieron masivamente para descentralizar el código.

## 🗂️ Módulos Principales (Resumen)

Para una explicación detallada de cada capa, consulta los siguientes documentos:
- **[MODULO_APP.md](MODULO_APP.md)**: Inicialización, estado global del `main.py`.
- **[MODULO_UI.md](MODULO_UI.md)**: Distribución de la interfaz visual Flet.
- **[MODULO_HANDLERS.md](MODULO_HANDLERS.md)**: Controladores y eventos (conexión UI ↔ Core).
- **[MODULOS_CORE.md](MODULOS_CORE.md)**: El corazón del procesamiento paralelo de Excel/CSV.
- **[MODULO_UTILS.md](MODULO_UTILS.md)**: Base de datos SQLite, lecturas de pandas seguras.

## 🔄 Flujo de Vida de una Operación Común

1. **Inicialización**: `main.py` llama a la capa `App` para armar Flet y revivir el historial.
2. **Interacción**: El usuario realiza clics en la capa de **Presentación** (la UI, sin lógica de datos).
3. **Dirección**: Un **Handler** toma las cajas de texto que llenó el usuario y valida que existan.
4. **Procesamiento**: El Handler pide a **Utils** que lea el archivo en crudo, y se lo pasa a la **Capa Core** (comparador/limpiador) para su transformación matemática.
5. **Finalización**: Core devuelve la tabla procesada. Handler le indica a **Utils** que guarde, y cambia el texto de la **UI** a "✓ Éxito".

---
*Documentación general del Gestor LCC HUB. Ver documentos específicos por módulo para mayor detalle.*
