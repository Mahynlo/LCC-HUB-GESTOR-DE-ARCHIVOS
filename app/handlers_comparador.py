"""
Handlers para el comparador de diferencias
Crea todos los handlers necesarios para las operaciones de comparación
"""
import flet as ft

from comparador import comparar_csv, extraer_estructura, comparar_con_estructura
from handlers.operaciones_basicas import (
    crear_handler_comparar_con_referencia,
    crear_handler_cargar_formato,
    crear_handler_usar_formato_default,
    crear_handler_comparar_con_estructura,
    crear_handler_ver_estructura
)


def crear_handlers_comparador(page, estado, log_comparador):
    """
    Crea todos los handlers para las operaciones de comparación
    
    Args:
        page: Página de Flet
        estado: Diccionario con el estado
        log_comparador: TextField para logs
    
    Returns:
        dict: Diccionario con todos los handlers y componentes
    """
    from flet_core import colors
    from ui.tabs import crear_resultado_text
    
    ruta_archivo_actual = estado['ruta_archivo_actual']
    ruta_archivo_referencia = estado['ruta_archivo_referencia']
    archivo_ref_text = estado['archivo_ref_text']
    archivo_formato_text = estado['archivo_formato_text']
    
    # Crear resultados separados
    resultado_comparar_ref = crear_resultado_text()
    resultado_comparar_estructura = crear_resultado_text()
    
    # Handler para seleccionar archivo de referencia
    def seleccionar_archivo_referencia(e: ft.FilePickerResultEvent):
        if e.files:
            import os
            ruta = e.files[0].path
            ruta_archivo_referencia["path"] = ruta
            archivo_ref_text.value = f"✅ {os.path.basename(ruta)}"
            archivo_ref_text.color = colors.BLUE_700
            page.update()
    
    picker_referencia = ft.FilePicker(on_result=seleccionar_archivo_referencia)
    page.overlay.append(picker_referencia)
    
    def btn_seleccionar_ref_click(e):
        picker_referencia.pick_files(
            dialog_title="Seleccionar archivo de referencia",
            allowed_extensions=["csv", "xlsx", "xls"],
            allow_multiple=False
        )
    
    # Crear handlers
    btn_comparar_con_ref_click = crear_handler_comparar_con_referencia(
        ruta_archivo_actual,
        ruta_archivo_referencia,
        resultado_comparar_ref,
        log_comparador,
        page,
        comparar_csv
    )
    
    btn_cargar_formato_click = crear_handler_cargar_formato(
        archivo_formato_text,
        resultado_comparar_estructura,
        log_comparador,
        page,
        extraer_estructura
    )
    
    btn_usar_default_click = crear_handler_usar_formato_default(
        archivo_formato_text,
        resultado_comparar_estructura,
        log_comparador,
        page,
        extraer_estructura
    )
    
    btn_comparar_estructura_click = crear_handler_comparar_con_estructura(
        ruta_archivo_actual,
        resultado_comparar_estructura,
        log_comparador,
        page,
        comparar_con_estructura
    )
    
    btn_ver_estructura_click = crear_handler_ver_estructura(
        resultado_comparar_estructura,
        log_comparador,
        page
    )
    
    return {
        'archivo_ref_text': archivo_ref_text,
        'archivo_formato_text': archivo_formato_text,
        'btn_seleccionar_ref_click': btn_seleccionar_ref_click,
        'btn_comparar_con_ref_click': btn_comparar_con_ref_click,
        'btn_cargar_formato_click': btn_cargar_formato_click,
        'btn_usar_default_click': btn_usar_default_click,
        'btn_comparar_estructura_click': btn_comparar_estructura_click,
        'btn_ver_estructura_click': btn_ver_estructura_click,
        'resultado_comparar_ref': resultado_comparar_ref,
        'resultado_comparar_estructura': resultado_comparar_estructura,
    }
