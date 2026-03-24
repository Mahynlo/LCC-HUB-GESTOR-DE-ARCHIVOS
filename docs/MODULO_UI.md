# Módulo UI - Interfaz Visual

## 📋 Descripción
El subdirectorio `ui/` está estructurado puramente para crear componentes del framework **Flet**. Aquí no hay consultas a bases de datos ni lógicas de negocios complejas; la meta es "sólo dibujar". Recientemente este módulo fue objeto de una refactorización ambiciosa (separando componentes enormes en carpetas modulares) para hacerlo un **87% más ligero** y libre de repeticiones.

## 📐 Árbol Visual y Submódulos

```text
┌─────────────────────────────────────────────────────────────┐
│                          app/ (Orquestador main)             │
│                      Inyecta la estructura principal         │
└────────────────────┬────────────────────────────────────────┘
                     │
        ┌────────────┴───────────┐
        │ Combina UI Frontends   │
┌───────▼─────────┐     ┌────────▼──────────────────────────┐
│ UI Izquierda    │     │ UI Central (Tabs Dinámicos)       │
│                 │     │                                   │
│                 │     │ ├── Tab Buscador / Privacidad     │
│ - Selector      │     │ ├── Tab Extractor                 │
│ - Historial     │     │ │   └── ui/extractor/ (Submódulo) │
│ - Info          │     │ ├── Tab Herramientas              │
│                 │     │ │   └── ui/tabs/ (Submódulo)      │
│                 │     │ └── Tab Cargar Oficiales          │
└─────────────────┘     └───────────────────────────────────┘
```

## 🏗️ Refactorizaciones: Carpetas dentro de UI
En lugar de archivos gigantes como era inicialmente, ahora la UI implementa un patrón "Componente por Archivo" estructurado en subcarpetas, lo cual unificó un montón de código repetitivo de Flet (Botones iguales, Grillas de log iguales).

1. **`ui/tabs/` (Herramientas Base)**
   Agrupa en un solo lugar la creación del panel dividido. Hay un generador universal `crear_panel_logs_lateral()` y se utiliza en `tab_ordenar.py`, `tab_limpiar.py` y `tab_comparar.py` inyectando botones limpios. Evita que reescribamos las tablas de colores 3 veces.

2. **`ui/extractor/` (Extracción Avanzada)**
   Debido a los múltiples botones y filtros cruzados que tiene la herramienta Extractora (Extracción Combinada, Base de Datos, Cargar CSVs), esta se dividió en `campos.py` (textfields) y `secciones.py` (contenedores).

3. **Herramientas a Nivel Raíz UI (`tab_buscador`, `tab_cargar_oficiales`)**
   Dibujan `DataTables` potentes en donde se pre-queman los interruptores de Switch y Botones de acción, pero cuyas funciones clic reaccionan directamente vía paso de variables `on_click=handler_pasado_por_parametro()`.

## 🎨 Aspectos Críticos de Flet

- **Colores e Iconografía**: Se maneja una paleta constante de azul claro (`BLUE_50`) y tipografía sistemática. Flet inyecta las variables estáticas y las recicla (Ej. `ft.Icon()`).
- **Responsividad**: Cuentan con comandos de expansión (`expand=True`) y scroll automático para que si el reporte del comparador es inmenso (miles de líneas de logs), el usuario pueda "scrollear" sin desajustar los menús vecinos.
- **Factory Pattern**: La interfaz existe en el aire como subrutinas `def crear_boton_accion()`. Hasta que `main.py` no compila la pantalla, los elementos no se materializan, lo que ahorra RAM.
