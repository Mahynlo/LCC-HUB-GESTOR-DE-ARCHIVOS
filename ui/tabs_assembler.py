"""
Ensamblador de tabs - Funciones de alto nivel para ensamblar tabs
ARCHIVO REFACTORIZADO - Contiene funciones de ensamblaje mientras que
los componentes individuales están en ui/tabs/

Este módulo contiene las funciones que combinan múltiples tabs en estructuras
superiores (subtabs de herramientas, tabs principales, columna derecha).
"""

# Importar componentes base desde el paquete tabs/
from .tabs import (
    crear_tab_ordenar,
    crear_tab_limpiar,
    crear_tab_comparar,
    crear_subtab_comparacion_referencia,
    crear_subtab_comparacion_estructura,
    crear_logs_area,
    crear_resultado_text,
)

# Importar Flet para las funciones de ensamblaje
import flet as ft
from flet_core import colors, icons


def crear_subtabs_herramientas(tab_comparar, tab_extractor, tab_limpiar, tab_ordenar):
    """
    Crea los sub-tabs de herramientas (las 4 operaciones originales)
    
    Args:
        tab_comparar: Contenido del tab de comparar
        tab_extractor: Contenido del tab de extraer datos
        tab_limpiar: Contenido del tab de limpiar datos
        tab_ordenar: Contenido del tab de ordenar columnas
    
    Returns:
        Tabs configurados con las herramientas
    """
    return ft.Tabs(
        selected_index=0,
        animation_duration=300,
        expand=True,
        tabs=[
            ft.Tab(
                text="Extraer Datos",
                icon=icons.FILTER_ALT,
                content=tab_extractor,
            ),
            ft.Tab(
                text="Ordenar Columnas",
                icon=icons.SORT,
                content=tab_ordenar,
            ),
            ft.Tab(
                text="Limpiar Datos",
                icon=icons.CLEANING_SERVICES,
                content=tab_limpiar,
            ),
            ft.Tab(
                text="Comparar Diferencias",
                icon=icons.COMPARE_ARROWS,
                content=tab_comparar,
            ),
        ],
    )


def crear_tabs(tab_buscador, tab_herramientas, tab_cargar_oficiales, tab_ayuda):
    """
    Crea el contenedor de tabs principales
    
    Args:
        tab_buscador: Contenido del tab de buscador
        tab_herramientas: Contenido del tab de herramientas (con los 4 sub-tabs)
        tab_cargar_oficiales: Contenido del tab de cargar datos oficiales
        tab_ayuda: Contenido del tab de ayuda
    
    Returns:
        Tabs configurados
    """
    return ft.Tabs(
        selected_index=0,
        animation_duration=300,
        expand=True,
        tabs=[
            ft.Tab(
                text="Buscador",
                icon=icons.SEARCH,
                content=tab_buscador,
            ),
            ft.Tab(
                text="Herramientas",
                icon=icons.BUILD,
                content=tab_herramientas,
            ),
            ft.Tab(
                text="Cargar datos de archivo oficial",
                icon=icons.UPLOAD_FILE,
                content=tab_cargar_oficiales,
            ),
            ft.Tab(
                text="Ayuda",
                icon=icons.HELP_OUTLINE,
                content=tab_ayuda,
            ),
        ],
    )


def crear_columna_derecha(tabs):
    """
    Crea el contenedor de la columna derecha con los tabs
    
    Args:
        tabs: Componente Tabs con todas las operaciones
    
    Returns:
        Container con los tabs
    """
    return ft.Container(
        content=tabs,
        padding=10,
        border=ft.border.all(1, colors.GREY_300),
        border_radius=10,
        expand=True,
    )


# Exportar todas las funciones para mantener compatibilidad
__all__ = [
    'crear_tab_ordenar',
    'crear_tab_limpiar',
    'crear_tab_comparar',
    'crear_subtab_comparacion_referencia',
    'crear_subtab_comparacion_estructura',
    'crear_logs_area',
    'crear_resultado_text',
    'crear_subtabs_herramientas',
    'crear_tabs',
    'crear_columna_derecha',
]
