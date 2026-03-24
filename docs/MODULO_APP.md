# Módulo App - Orquestación Raíz

## 📋 Descripción
La capeta `app/` fue instanciada tras la refactorización para quitarle responsabilidades masivas a `main.py`. Su única tarea es la **orquestación global**: construir la arquitectura base de Flet, ensamblar la distribución visual híbrida (Izquierda / Central) e inicializar las variables persistentes.

## 📐 Estructura de Inicialización

```text
┌─────────────────────────────────────────────────────────────┐
│                       main.py (Raíz)                         │
│                  - Inicia la Ventana Flet                    │
└───────────────────────────┬─────────────────────────────────┘
                            │ Delega
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                       MÓDULO APP                             │
│                                                              │
│  ┌──────────────────────┐        ┌───────────────────────┐   │
│  │      estado.py       │        │ tabs_principales.py   │   │
│  │ (Diccionario Global) │        │   (Ensamblador UI)    │   │
│  └─────────┬────────────┘        └───────────┬───────────┘   │
│            │                                 │               │
└────────────┼─────────────────────────────────┼───────────────┘
             │                                 │
             ▼                                 ▼
┌─────────────────────────┐        ┌─────────────────────────┐
│ Controladores (Handlers)│        │  Capa de Interfaz (UI)  │
│ - Leen y cambian estado │        │ - Columna Izquierda     │
│ - Actualizan la UI      │        │ - Pestañas Centrales    │
└─────────────────────────┘        └─────────────────────────┘
```

## 🗂️ Archivos de la Capa

### `estado.py`
Provee una función indispensable: `inicializar_estado(page)`.
Como el framework Flet está construido sobre arquitectura orientada a eventos en red (incluso de manera local), carecer de un diccionario de estado global resulta en colapsos UI tras varios clics cruzados.
- **¿Qué guarda?**: Referencias directas de memoria a los "Rows", "Columns", y "Textfields" que necesitan actualizarse desde los Handlers.
- **Ejemplo**: Guarda `{'log_comparar': TextComponent}` para que cuando el Core termine de correr, el Handler busque esa llave en el diccionario y cambie el mensaje de pantalla.

### `tabs_principales.py`
Se encarga netamente del "Layout" topologico del programa.
1. Solicita la "Columna Izquierda" a UI.
2. Solicita el "Contenedor Derecho" (Pestañas Flet).
3. Construye un `ft.Row()` expandido con ambos elementos.
4. Devuelve la estructura ensamblada al `main.py` para que éste sólo la asigne con un `page.add()`.

## 🔄 Rol del `main.py`
Tras delegar la creación Visual a `UI`, la lógica a `Core` y la disposición de Ventanas a `App`, el `main.py` quedó sumamente simplificado:
Solo define título de ventana, inactiva los bordes aburridos de Windows por unos personalizados de Flet, invoca el diccionario global al abrir y finalmente levanta la aplicación. Su tamaño es apenas una veintena de líneas lógicas, lo cual es ideal en la ingeniería de Software moderna.
