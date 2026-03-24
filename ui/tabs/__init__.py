"""
Módulo tabs - Componentes de UI para tabs de operaciones
Refactorizado para mejor organización y mantenibilidad

NOTA: Este __init__.py solo exporta los componentes base.
Las funciones de ensamblaje (crear_tabs, crear_subtabs_herramientas, crear_columna_derecha)
están en ui.tabs (el archivo tabs.py en el nivel superior)
"""

from .tab_ordenar import crear_tab_ordenar
from .tab_limpiar import crear_tab_limpiar
from .tab_comparar import crear_tab_comparar, crear_subtab_comparacion_referencia, crear_subtab_comparacion_estructura
from .utilidades import crear_logs_area, crear_resultado_text, crear_panel_logs_lateral

__all__ = [
    'crear_tab_ordenar',
    'crear_tab_limpiar',
    'crear_tab_comparar',
    'crear_subtab_comparacion_referencia',
    'crear_subtab_comparacion_estructura',
    'crear_logs_area',
    'crear_resultado_text',
    'crear_panel_logs_lateral',
]
