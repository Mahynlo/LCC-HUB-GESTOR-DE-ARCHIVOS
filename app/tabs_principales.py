"""
Tabs principales de la aplicación
Ensambla todos los tabs: Buscador, Extractor, Herramientas, Cargar oficiales
"""
import flet as ft
from flet_core import colors, icons

from ordenar_columnas import ordenar_columnas
from limpiador import limpiar_materias
from extractor import extraer_columnas, extraer_filas_por_criterio

from utils.file_reader import leer_archivo_universal, guardar_archivo_universal
from utils.storage import guardar_columnas_extraer, guardar_criterios_busqueda

from ui.tabs import crear_tab_ordenar, crear_tab_limpiar, crear_tab_comparar, crear_logs_area, crear_resultado_text
from ui.tabs import crear_subtab_comparacion_referencia, crear_subtab_comparacion_estructura
from ui.tab_extractor import (
    crear_campos_extractor,
    crear_campos_extractor_combinado,
    crear_seccion_combinada,
    crear_seccion_columnas,
    crear_seccion_filas,
    crear_seccion_ordenar,
    crear_seccion_limpiar,
    crear_tab_extractor
)
from ui.tab_buscador import crear_tab_buscador
from ui.tab_cargar_oficiales import crear_tab_cargar_oficiales
from ui.tab_ayuda import crear_tab_ayuda

from handlers.operaciones_basicas import crear_handler_ordenar_moderno, crear_handler_limpiar
from handlers.extraccion import (
    crear_handler_extraer_columnas,
    crear_handler_extraer_filas,
    crear_handler_extraer_combinado
)

from .handlers_comparador import crear_handlers_comparador


def crear_tabs_principales(page, estado):
    """
    Crea todos los tabs principales de la aplicación
    
    Args:
        page: Página de Flet
        estado: Diccionario con el estado de la aplicación
    
    Returns:
        Tabs: Componente de tabs principales
    """
    # Extraer del estado
    db_manager = estado['db_manager']
    ruta_archivo_actual = estado['ruta_archivo_actual']
    columnas_guardadas = estado['columnas_guardadas']
    criterios_guardados = estado['criterios_guardados']
    
    # Crear áreas de logs y resultados
    log_comparador = crear_logs_area()
    log_extractor = crear_logs_area()
    log_limpiar = crear_logs_area()
    log_ordenador = crear_logs_area()
    
    resultado_extractor = crear_resultado_text()
    resultado_limpiar = crear_resultado_text()
    resultado_ordenar = crear_resultado_text()
    
    # ===== CREAR HANDLERS COMPARADOR =====
    handlers_comparador = crear_handlers_comparador(page, estado, log_comparador)
    
    # ===== CREAR CAMPOS EXTRACTOR =====
    (columnas_extraer, expedientes_buscar, nombres_buscar, 
     nombre_archivo_extractor, formato_archivo_extractor, 
     ruta_guardado_extractor, picker_guardado_extractor) = crear_campos_extractor()
    
    (columnas_extraer_combo, criterios_busqueda_combo, nombre_archivo_combo, 
     formato_archivo_combo, ruta_guardado_combo, picker_guardado_combo,
     picker_criterios_combo) = crear_campos_extractor_combinado(
        columnas_guardadas,
        criterios_guardados
    )
    
    # ===== CREAR HANDLERS PARA HERRAMIENTAS =====
    btn_ordenar_moderno_click = crear_handler_ordenar_moderno(
        ruta_archivo_actual,
        nombre_archivo_extractor,
        formato_archivo_extractor,
        ruta_guardado_extractor,
        resultado_extractor,
        log_extractor,
        page,
        ordenar_columnas
    )
    
    btn_limpiar_click = crear_handler_limpiar(
        ruta_archivo_actual,
        nombre_archivo_extractor,
        formato_archivo_extractor,
        ruta_guardado_extractor,
        resultado_limpiar,
        log_limpiar,
        page,
        limpiar_materias
    )
    
    # ===== CREAR HANDLERS EXTRACCIÓN =====
    btn_extraer_columnas_click = crear_handler_extraer_columnas(
        ruta_archivo_actual,
        columnas_extraer,
        nombre_archivo_extractor,
        formato_archivo_extractor,
        ruta_guardado_extractor,
        resultado_extractor,
        log_extractor,
        page,
        extraer_columnas
    )
    
    btn_extraer_filas_click = crear_handler_extraer_filas(
        ruta_archivo_actual,
        expedientes_buscar,
        nombres_buscar,
        nombre_archivo_extractor,
        formato_archivo_extractor,
        ruta_guardado_extractor,
        resultado_extractor,
        log_extractor,
        page,
        extraer_filas_por_criterio
    )
    
    btn_extraer_combinado_click = crear_handler_extraer_combinado(
        ruta_archivo_actual,
        columnas_extraer_combo,
        criterios_busqueda_combo,
        nombre_archivo_combo,
        formato_archivo_combo,
        ruta_guardado_combo,
        resultado_extractor,
        log_extractor,
        page,
        leer_archivo_universal,
        guardar_archivo_universal,
        guardar_columnas_extraer,
        guardar_criterios_busqueda
    )
    
    # ===== CREAR SECCIONES =====
    seccion_combinada = crear_seccion_combinada(
        columnas_extraer_combo,
        criterios_busqueda_combo,
        nombre_archivo_combo,
        formato_archivo_combo,
        ruta_guardado_combo,
        picker_guardado_combo,
        picker_criterios_combo,
        btn_extraer_combinado_click,
        page
    )
    
    seccion_columnas = crear_seccion_columnas(
        columnas_extraer,
        nombre_archivo_extractor,
        formato_archivo_extractor,
        ruta_guardado_extractor,
        picker_guardado_extractor,
        btn_extraer_columnas_click,
        page
    )
    
    seccion_filas = crear_seccion_filas(
        expedientes_buscar,
        nombres_buscar,
        nombre_archivo_extractor,
        formato_archivo_extractor,
        ruta_guardado_extractor,
        picker_guardado_extractor,
        btn_extraer_filas_click,
        page
    )
    
    seccion_ordenar = crear_seccion_ordenar(
        nombre_archivo_extractor,
        formato_archivo_extractor,
        ruta_guardado_extractor,
        picker_guardado_extractor,
        btn_ordenar_moderno_click,
        page
    )
    
    seccion_limpiar = crear_seccion_limpiar(
        nombre_archivo_extractor,
        formato_archivo_extractor,
        ruta_guardado_extractor,
        picker_guardado_extractor,
        btn_limpiar_click,
        page
    )
    
    # ===== CREAR SUB-TABS COMPARADOR =====
    subtab_referencia = crear_subtab_comparacion_referencia(
        page,
        handlers_comparador['archivo_ref_text'],
        handlers_comparador['btn_seleccionar_ref_click'],
        handlers_comparador['btn_comparar_con_ref_click'],
        handlers_comparador['resultado_comparar_ref'],
    )
    
    subtab_estructura = crear_subtab_comparacion_estructura(
        page,
        handlers_comparador['archivo_formato_text'],
        handlers_comparador['btn_cargar_formato_click'],
        handlers_comparador['btn_usar_default_click'],
        handlers_comparador['btn_comparar_estructura_click'],
        handlers_comparador['btn_ver_estructura_click'],
        handlers_comparador['resultado_comparar_estructura'],
    )
    
    # ===== CREAR TABS HERRAMIENTAS =====
    tab_comparar = crear_tab_comparar(subtab_referencia, subtab_estructura, log_comparador)
    tab_extractor = crear_tab_extractor(
        seccion_combinada,
        seccion_columnas,
        seccion_filas,
        seccion_ordenar,
        None,
        resultado_extractor,
        log_extractor
    )
    tab_ordenar = crear_tab_ordenar(seccion_ordenar, resultado_ordenar, log_ordenador)
    tab_limpiar = crear_tab_limpiar(seccion_limpiar, resultado_limpiar, log_limpiar)
    
    # ===== CREAR SUB-TABS HERRAMIENTAS =====
    subtabs_herramientas = ft.Tabs(
        selected_index=0,
        animation_duration=300,
        expand=True,
        tabs=[
            ft.Tab(text="Ordenar Columnas", icon=icons.SORT, content=tab_ordenar),
            ft.Tab(text="Limpiar Datos", icon=icons.CLEANING_SERVICES, content=tab_limpiar),
            ft.Tab(text="Comparar Diferencias", icon=icons.COMPARE_ARROWS, content=tab_comparar),
        ],
    )
    
    tab_herramientas = ft.Container(content=subtabs_herramientas, padding=0, expand=True)
    
    # ===== CREAR TABS PRINCIPALES =====
    tab_buscador = crear_tab_buscador(page, db_manager)
    tab_cargar_oficiales = crear_tab_cargar_oficiales(page, db_manager)
    tab_ayuda = crear_tab_ayuda(page)
    
    return ft.Tabs(
        selected_index=0,
        animation_duration=300,
        expand=True,
        tabs=[
            ft.Tab(text="Buscador", icon=icons.SEARCH, content=tab_buscador),
            ft.Tab(text="Extractor", icon=icons.FILTER_ALT, content=tab_extractor),
            ft.Tab(text="Herramientas", icon=icons.BUILD, content=tab_herramientas),
            ft.Tab(text="Cargar datos de archivo oficial", icon=icons.UPLOAD_FILE, content=tab_cargar_oficiales),
            ft.Tab(text="Ayuda", icon=icons.HELP_OUTLINE, content=tab_ayuda),
        ],
    )
