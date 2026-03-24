# Módulos Core - Lógica de Negocio

## 📋 Descripción
Los **módulos Core** contienen la lógica de negocio puramente algorítmica de la aplicación. Son los scripts raíz y operan de forma 100% ajena a la interfaz de usuario (Flet). Son capaces de ejecutarse de manera "standalone" e implementan manipulaciones masivas de datos.

## 📐 Arquitectura de Operación

```text
┌──────────────────────────────────────────────────────────────┐
│                    HANDLERS (Capa Controladora)               │
└────────────────────┬─────────────────────────────────────────┘
                     │ Instancia a las funciones del Core
                     ▼
┌──────────────────────────────────────────────────────────────┐
│                   MÓDULOS CORE                                │
│                                                               │
│  ┌───────────────┐  ┌───────────────┐  ┌──────────────┐    │
│  │   Ordenador   │  │   Limpiador   │  │  Comparador  │    │
│  │               │  │               │  │              │    │
│  └───────┬───────┘  └───────┬───────┘  └──────┬───────┘    │
│          └──────────────────┴─────────────────┘            │
│                             │                              │
│                  ┌──────────▼───────┐                      │
│                  │    Extractor     │                      │
│                  └──────────────────┘                      │
└──────────────────────────────────────────────────────────────┘
                            │ Usa utilidades para E/S
                            ▼
┌──────────────────────────────────────────────────────────────┐
│                    UTILS (Capa de Soporte)                    │
│         (file_reader para CSV/Excel, storage, etc.)           │
└──────────────────────────────────────────────────────────────┘
```

## 🛠️ Herramientas Centrales (Scripts)

### 1. `ordenar_columnas.py`
**Propósito:**
Mapea archivos CSV/Excel caóticos para alinearlos al **Estándar LCC Hub**. Posee una lista "quemada" de 26 columnas obligatorias (Ej. *NOMBRE PROGRAMA*, *CLAVE PROGRAMA*, *PLAN*, *EXPEDIENTE*, etc.).
**Desempeño:** Identifica columnas sobrantes de manera automática, y desecha las no usadas mientras reordena las requeridas.

### 2. `limpiador.py`
**Propósito:**
Pule formatos de datos erróneos ingresados por personal de captura en celdas críticas (ejemplo: Columnas de Materias).
**Transformaciones Comunes:**
- Remover comas divisorias: `"MAT1, MAT2"` → `"MAT1 MAT2"`
- Acomodo de niveles en inglés: `"3 de 4 ACREDITADO"` → `"3"`
- Sustituir `"nan"` o vacíos por celdas limpias sin valor en Pandas.

### 3. `comparador.py`
**Propósito:**
Contrasta estructuras en reportes nuevos contra reportes validados.
**Alcance:**
- Compara total de columnas y nombres para alertar divergencias.
- Posee un analizador inteligente (`detectar_formato()`) que transforma datos crudos en metadatos (ej: `juan@correo.com` se interpreta como patrón `<EMAIL>`, `1234` como `<NUM>`).
- Revisa si las limpiezas de celdas (eliminar comas) aplicaron correctamente antes de subir archivos finales.

### 4. `extractor.py`
**Propósito:**
Disecciona archivos de gran volumen.
**Modos:**
- *Recorte Vertical:* Lee listados inmensos y escupe sólo las 2 o 3 columnas que pidió el usuario.
- *Recorte Horizontal (Filas):* Busca expedientes idénticos o nombres parciales en un listado matriz, e ignora a cualquier otro estudiante no mencionado en los parámetros.

---
*Responsable: Módulos Core - Gestor LCC HUB. Código optimizado con Pandas de evaluación "lazy" para procesar >10,000 filas en pocos segundos sin comprometer RAM.*
