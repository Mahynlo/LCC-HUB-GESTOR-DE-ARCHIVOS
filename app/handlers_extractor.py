"""
Handlers para operaciones del extractor
Maneja todos los eventos relacionados con extracción de datos
"""
import flet as ft

from extractor import extraer_columnas, extraer_filas_por_criterio
from ordenar_columnas import ordenar_columnas
from limpiador import limpiar_materias

from utils.file_reader import leer_archivo_universal, guardar_archivo_universal
from utils.storage import guardar_columnas_extraer, guardar_criterios_busqueda

from handlers.operaciones_basicas import crear_handler_ordenar_moderno, crear_handler_limpiar
from handlers.extraccion import (
    crear_handler_extraer_columnas,
    crear_handler_extraer_filas,
    crear_handler_extraer_combinado
)


def crear_handlers_extractor(page, ruta_archivo_actual, campos_extractor, logs_y_resultados):
    """
    Crea todos los handlers relacionados con el extractor
    
    Args:
        page: Página de Flet
        ruta_archivo_actual: Diccionario con ruta del archivo actual
        campos_extractor: Diccionario con campos del extractor
        logs_y_resultados: Diccionario con áreas de logs y resultados
    
    Returns:
        dict: Diccionario con todos los handlers creados
    """
    # Extraer campos
    columnas_extraer = campos_extractor['columnas_extraer']
    expedientes_buscar = campos_extractor['expedientes_buscar']
    nombres_buscar = campos_extractor['nombres_buscar']
    nombre_archivo_extractor = campos_extractor['nombre_archivo_extractor']
    formato_archivo_extractor = campos_extractor['formato_archivo_extractor']
    ruta_guardado_extractor = campos_extractor['ruta_guardado_extractor']
    
    columnas_extraer_combo = campos_extractor['columnas_extraer_combo']
    criterios_busqueda_combo = campos_extractor['criterios_busqueda_combo']
    nombre_archivo_combo = campos_extractor['nombre_archivo_combo']
    formato_archivo_combo = campos_extractor['formato_archivo_combo']
    ruta_guardado_combo = campos_extractor['ruta_guardado_combo']
    
    # Extraer logs y resultados
    log_extractor = logs_y_resultados['log_extractor']
    resultado_extractor = logs_y_resultados['resultado_extractor']
    log_limpiar = logs_y_resultados['log_limpiar']
    resultado_limpiar = logs_y_resultados['resultado_limpiar']
    log_ordenador = logs_y_resultados['log_ordenador']
    resultado_ordenar = logs_y_resultados['resultado_ordenar']
    
    # ===== CREAR HANDLERS DE EXTRACCIÓN =====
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
    
    # ===== CREAR HANDLERS DE HERRAMIENTAS =====
    btn_ordenar_moderno_click = crear_handler_ordenar_moderno(
        ruta_archivo_actual,
        nombre_archivo_extractor,
        formato_archivo_extractor,
        ruta_guardado_extractor,
        resultado_ordenar,
        log_ordenador,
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
    
    return {
        'btn_extraer_columnas_click': btn_extraer_columnas_click,
        'btn_extraer_filas_click': btn_extraer_filas_click,
        'btn_extraer_combinado_click': btn_extraer_combinado_click,
        'btn_ordenar_moderno_click': btn_ordenar_moderno_click,
        'btn_limpiar_click': btn_limpiar_click,
    }
