# Módulo Utils - Herramientas Transversales

## 📋 Descripción
La capa `utils/` no sabe nada de Flet ni de reglas del negocio. Solo sabe sobre **manejo de archivos de computadora**, **bases de datos SQLite** y **lectura universal de encodings**. Estos módulos brindan soporte incondicional al Core o a los Handlers cuando necesitan comunicarse con el sistema operativo (Windows/Mac).

## 🗄️ Estructura de Utilidades

```text
┌────────────────────────────────────────────────────────┐
│                   MÓDULOS DE APLICACIÓN                │
│                 (Handlers, Core, Main)                 │
└───────────────────────┬────────────────────────────────┘
                        │
┌───────────────────────▼────────────────────────────────┐
│                   CAPA DE UTILIDADES                   │
│                                                        │
│ ┌──────────────┐ ┌────────────┐ ┌───────────────────┐  │
│ │ file_reader  │ │  storage   │ │     paths         │  │
│ │ (I/O Lógico) │ │ (Estado UI)│ │ (Rutas del SO)    │  │
│ └──────┬───────┘ └──────┬─────┘ └─────────┬─────────┘  │
│        │                │                 │            │
│        │                ▼                 │            │
│        │         ┌────────────┐           │            │
│        │         │  database  │           │            │
│        │         │ (SQLite 3) │           │            │
│        │         └────────────┘           │            │
└────────┼──────────────────────────────────┼────────────┘
         │                                  │
         ▼                                  ▼
┌──────────────────┐               ┌──────────────────┐
│   Archivos OS    │               │  Configuración   │
│   (CSV, Excel)   │               │   (JSON/DB)      │
└──────────────────┘               └──────────────────┘
```

## 🛠️ Servicios Disponibles

### 1. `file_reader.py` (Lectura Universal)
Es el guardián de la aplicación contra el principal enemigo: **Los Encodings de Windows y Macs**.
Cuando el usuario sube un CSV, Excel puede haberlo guardado en UTF-8, ANSI, ISO-8859-1 o CP1252.
Si Pandas intenta leerlo directo, el programa colapsa. `file_reader` engulle el archivo, detecta qué formato es y se lo envía "pre-limpiado" en UTF-8 puro a Pandas, garantizando 0% de cierres inesperados por comas o tildes rotas.

### 2. `database.py` (Manejador SQLite de Estudiantes)
Esta base de datos `alumnos.db` fue crucial para la funcionalidad del Extractor Inteligente.
- Posee las tablas: `alumnos` (Datos generales de estudiantes) y `autorizaciones` (Historial de aprobaciones de LCC HUB).
- **¿Qué resuelve?** Evita tener que comparar enormes Excel cada vez. Se carga una base oficial de Control Escolar, se registra quién está verificado, y los Extractores piden permiso a esta base para decidir qué datos recortar y qué datos tirar. Todo se manipula con SQL nativo desde Python.

### 3. `storage.py` (Persistencia del Usuario)
Cuando cierras la aplicación y la vuelves a abrir, el programa recuerda qué carpetas seleccionaste la última vez. Esto es gracias a `storage.py`. Emplea un archivo `.json` de preferencias local para que la experiencia de usuario se sienta nativa, además de proporcionar la instancia `page.client_storage` a lo largo de toda la UI sin conflictos.

### 4. `paths.py` (Caminos del OS)
Asegura que las rutas `storage/data/` funcionen igual si corres el programa en Windows (`C:\...`) o en Mac (`/Users/...`). Combina `os.path.join()` para centralizar dónde se guardan las descargas y dónde los reportes log.
