"""
Componentes de UI para el tab de extracción de datos

NOTA: Este módulo ha sido refactorizado y dividido en submódulos.
Las funciones se importan desde ui/extractor/ para mantener compatibilidad.

Estructura del módulo extractor/:
- campos.py: Campos de entrada (TextFields, Dropdowns)
- handlers_carga.py: Handlers para cargar datos desde BD o archivos
- secciones.py: Secciones UI para diferentes modos de extracción
- tab_principal.py: Ensamblado del tab con layout y logs
- __init__.py: Exporta todas las funciones públicas
"""

# Importar todo desde el módulo extractor
from .extractor import (
    crear_campos_extractor,
    crear_campos_extractor_combinado,
    crear_seccion_combinada,
    crear_seccion_columnas,
    crear_seccion_filas,
    crear_seccion_ordenar,
    crear_seccion_limpiar,
    crear_tab_extractor
)

# Exportar para mantener compatibilidad con imports existentes
__all__ = [
    'crear_campos_extractor',
    'crear_campos_extractor_combinado',
    'crear_seccion_combinada',
    'crear_seccion_columnas',
    'crear_seccion_filas',
    'crear_seccion_ordenar',
    'crear_seccion_limpiar',
    'crear_tab_extractor'
]
