"""
Módulo de aplicación
Componentes principales de la aplicación organizados
"""

from .estado import inicializar_estado
from .columna_izquierda import crear_columna_izquierda_app
from .tabs_principales import crear_tabs_principales
from .handlers_comparador import crear_handlers_comparador
from .handlers_extractor import crear_handlers_extractor

__all__ = [
    'inicializar_estado',
    'crear_columna_izquierda_app',
    'crear_tabs_principales',
    'crear_handlers_comparador',
    'crear_handlers_extractor'
]
