"""
Módulo de extractor de datos
Componentes UI organizados para la extracción de datos
"""

from .campos import crear_campos_extractor, crear_campos_extractor_combinado
from .secciones import (
    crear_seccion_combinada,
    crear_seccion_columnas,
    crear_seccion_filas,
    crear_seccion_ordenar,
    crear_seccion_limpiar
)
from .tab_principal import crear_tab_extractor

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
