"""
Estado de la aplicación
Inicializa y gestiona el estado global de la aplicación
"""
import flet as ft
from flet_core import colors
import os

from utils.storage import (
    obtener_historial_archivos,
    obtener_columnas_guardadas,
    obtener_criterios_guardados
)
from utils.database import DatabaseManager


def inicializar_estado(page):
    """
    Inicializa el estado de la aplicación
    
    Returns:
        dict: Diccionario con todo el estado de la aplicación
    """
    # Inicializar gestor de base de datos
    db_manager = DatabaseManager()
    
    # Recuperar datos del almacenamiento
    historial_archivos = obtener_historial_archivos(page)
    columnas_guardadas = obtener_columnas_guardadas(page)
    criterios_guardados = obtener_criterios_guardados(page)
    
    # Crear textos para mostrar archivo seleccionado
    nombre_archivo_text = ft.Text(
        value="Ningún archivo seleccionado",
        size=14,
        weight=ft.FontWeight.BOLD,
        color=colors.GREY_600
    )
    ruta_archivo_text = ft.Text(
        value="",
        size=10,
        color=colors.GREY_500,
        italic=True
    )
    archivo_seleccionado = ft.Column([
        nombre_archivo_text,
        ruta_archivo_text,
    ], spacing=2)
    
    # Ruta del archivo actual
    ruta_archivo_actual = {"path": ""}
    
    # Estado para comparador
    ruta_archivo_referencia = {"path": ""}
    archivo_ref_text = ft.Text(
        value="No se ha seleccionado archivo de referencia",
        size=12,
        color=colors.GREY_600,
        italic=True
    )
    
    archivo_formato_text = ft.Text(
        value="No hay formato cargado",
        size=12,
        color=colors.GREY_600,
        italic=True
    )
    
    return {
        'db_manager': db_manager,
        'historial_archivos': historial_archivos,
        'columnas_guardadas': columnas_guardadas,
        'criterios_guardados': criterios_guardados,
        'nombre_archivo_text': nombre_archivo_text,
        'ruta_archivo_text': ruta_archivo_text,
        'archivo_seleccionado': archivo_seleccionado,
        'ruta_archivo_actual': ruta_archivo_actual,
        'ruta_archivo_referencia': ruta_archivo_referencia,
        'archivo_ref_text': archivo_ref_text,
        'archivo_formato_text': archivo_formato_text,
    }
