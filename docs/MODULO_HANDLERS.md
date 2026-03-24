# Módulo Handlers - Capa de Control

## 📋 Descripción
La capa de **handlers** actúa como puente entre la Interfaz UI visual, la Utilidades transversales y la lógica de cerebro (Core). Los handlers capturan lo que escribe el usuario, deciden si la instrucción tiene sentido, mandan a procesarlo, y envían notificaciones visuales del estado final.

## 🏗️ Diagrama de Mediación

```text
┌───────────────────────────────────────────────────────────────┐
│                      CAPA DE UI (Visual)                       │
│              (Botones, Textfields y Eventos)                   │
└───────────────────────────┬───────────────────────────────────┘
                            │ Invoca
                            ▼
┌───────────────────────────────────────────────────────────────┐
│                   CAPA DE HANDLERS                             │
│                                                                │
│  ┌──────────────────┐        ┌──────────────────┐            │
│  │  1. Validación   │───────▶│  2. Coordinación │            │
│  │  (Rutas/Campos)  │        │  (Invoca Core)   │            │
│  └──────────────────┘        └──────────────────┘            │
│           │                            │                       │
│           │                            ▼                       │
│           │                  ┌──────────────────┐             │
│           │                  │  3. Cambios UI   │             │
│           │                  │ (Cargar Logs/Pop)│             │
│           │                  └──────────────────┘             │
│           ▼ Errores Atrapados                                  │
└───────────────────────────────────────────────────────────────┘
            │ Delega Trabajo Pesado
            ▼
┌───────────────────────────────────────────────────────────────┐
│              CAPA DE LÓGICA CORE Y UTILITIES                   │
│         (ordenar, limpiar, db_manager, comparador, etc.)       │
└───────────────────────────────────────────────────────────────┘
```

## 🗂️ Organización de Archivos

Para evitar que el controlador se vuelva gigante, está dividido en sectores de negocio dentro de `handlers/`:

### 1. `operaciones_basicas.py`
Maneja las operaciones sencillas y robustas. Provee manipuladores (`crear_handler_*`) para:
- **Ordenador Moderno:** Configura salidas, atrapa errores de "Archivo no encontrado" y actualiza la UI a "✅ Completado".
- **Limpiador:** Activa la transformación de materias, canalizando el output textual (los resúmenes de `print()` del Core) directamente a las cajas grises de Flet (`log_limpiar.value`).
- **Comparador:** Coordina la confrontación entre archivos, la carga de formatos base a la memoria (vía Utilidades de almacenamiento de sesión local) y el uso del formato por default de LCC HUB.

### 2. `extraccion.py` (Incluyendo Datos Autorizados)
Maneja los filtros y disecciones avanzadas apoyado de la base de datos de "Estudiantes Autorizados":
- **Extraer Columnas / Filas Simples:** Vigila que las listas ingresadas (separadas por comas en UI) sean lógicas antes de fatigar al procesador.
- **Extracción Combinada (Filtro Legal):** 
  En esta sección ocurre magia. El Handler verifica con la Utilidad `DatabaseManager` si el usuario decidió extraer datos basado en los registros oficiales. Lee SQLite, filtra qué estudiantes están verificados (`autorizados = 1`), alimenta la búsqueda horizontal, recorta las columnas requeridas y asegura total cumplimiento de las reglas del departamento antes de guardar el CSV resultante en el `output/`.

## ⚙️ Patrón Típico de Ejecución
Todos los Handlers manejan un envoltorio de Try/Catch unificado para la resiliencia:
1. Pinta UI naranja "⏳ Procesando...".
2. Captura lo que la consola iría a escupir (`redirect_stdout`) usando *io.StringIO* para redirigir el texto al log Flet.
3. Actualiza UI a verde "✅ Operación completada".
4. Si las utilidades arrojan errores críticos (`FileNotFound`), actualiza interfaz a rojo ❌ para que la aplicación nunca se caiga en la computadora del usuario.
