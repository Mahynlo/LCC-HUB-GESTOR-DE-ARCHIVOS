"""Módulo de componentes de UI"""
from .columna_izquierda import (
    crear_columna_izquierda,
    crear_selector_archivo,
    crear_dropdown_historial,
    crear_campo_salida
)

# Importar componentes base desde el paquete ui/tabs/
from .tabs import (
    crear_tab_ordenar,
    crear_tab_limpiar,
    crear_tab_comparar,
    crear_logs_area,
    crear_resultado_text,
)

# Importar funciones de ensamblaje desde tabs_assembler.py
from .tabs_assembler import (
    crear_tabs,
    crear_subtabs_herramientas,
    crear_columna_derecha,
)

from .tab_extractor import (
    crear_campos_extractor,
    crear_campos_extractor_combinado,
    crear_seccion_combinada,
    crear_seccion_columnas,
    crear_seccion_filas,
    crear_tab_extractor
)

__all__ = [
    # columna_izquierda
    'crear_columna_izquierda',
    'crear_selector_archivo',
    'crear_dropdown_historial',
    'crear_campo_salida',
    # tabs
    'crear_tab_ordenar',
    'crear_tab_limpiar',
    'crear_tab_comparar',
    'crear_logs_area',
    'crear_resultado_text',
    'crear_tabs',
    'crear_subtabs_herramientas',
    'crear_columna_derecha',
    # tab_extractor
    'crear_campos_extractor',
    'crear_campos_extractor_combinado',
    'crear_seccion_combinada',
    'crear_seccion_columnas',
    'crear_seccion_filas',
    'crear_tab_extractor'
]
