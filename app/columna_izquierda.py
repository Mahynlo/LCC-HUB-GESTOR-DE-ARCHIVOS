"""
Columna izquierda de la aplicación
Selector de archivos y archivos recientes
"""
import flet as ft
from flet_core import colors, icons
import os

from ui.columna_izquierda import crear_selector_archivo, crear_dropdown_historial
from utils.storage import guardar_en_historial


def crear_columna_izquierda_app(page, estado):
    """
    Crea la columna izquierda completa con selector de archivos
    
    Args:
        page: Página de Flet
        estado: Diccionario con el estado de la aplicación
    
    Returns:
        Container con la columna izquierda
    """
    # Extraer del estado
    ruta_archivo_actual = estado['ruta_archivo_actual']
    historial_archivos = estado['historial_archivos']
    nombre_archivo_text = estado['nombre_archivo_text']
    ruta_archivo_text = estado['ruta_archivo_text']
    archivo_seleccionado = estado['archivo_seleccionado']
    
    # Función para seleccionar de historial
    def seleccionar_de_historial(ruta):
        if ruta:
            ruta_archivo_actual["path"] = ruta
            nombre_archivo_text.value = f"📁 {os.path.basename(ruta)}"
            nombre_archivo_text.color = colors.GREEN_700
            ruta_archivo_text.value = os.path.dirname(ruta)
            ruta_archivo_text.color = colors.GREY_500
            page.update()
    
    # Función para actualizar dropdown
    def actualizar_dropdown_historial():
        if historial_archivos:
            # Crear opciones con formato personalizado
            opciones = []
            for ruta in historial_archivos:
                nombre_archivo = os.path.basename(ruta)
                opciones.append(
                    ft.dropdown.Option(
                        key=ruta,
                        text=f"{nombre_archivo}"
                    )
                )
            archivo_dropdown.options = opciones
            archivo_dropdown.visible = True
        else:
            archivo_dropdown.visible = False
        page.update()
    
    # Crear componentes
    archivo_dropdown = crear_dropdown_historial(historial_archivos, seleccionar_de_historial)
    
    selector_archivo, btn_seleccionar_archivo = crear_selector_archivo(
        page,
        ruta_archivo_actual,
        nombre_archivo_text,
        ruta_archivo_text,
        lambda ruta: guardar_en_historial(page, ruta, historial_archivos, actualizar_dropdown_historial)
    )
    
    actualizar_dropdown_historial()
    
    # Botón de seleccionar archivo
    btn_seleccionar = ft.ElevatedButton(
        "Seleccionar Archivo",
        icon=icons.UPLOAD_FILE,
        on_click=lambda e: selector_archivo.pick_files(
            dialog_title="Seleccionar archivo",
            allowed_extensions=["csv", "xlsx", "xls"],
            allow_multiple=False
        ),
        style=ft.ButtonStyle(
            color=colors.WHITE,
            bgcolor=colors.BLUE_700,
        ),
        height=40,
        width=250,
    )
    
    # Construir columna izquierda
    return ft.Container(
        content=ft.Column([
            ft.Row([
                ft.Icon(icons.FOLDER_OPEN, size=20, color=colors.ORANGE_700),
                ft.Text("Selección de Archivos", size=16, weight=ft.FontWeight.BOLD),
            ], spacing=8),
            
            ft.Container(height=15),
            btn_seleccionar,
            ft.Container(height=10),
            archivo_seleccionado,
            ft.Container(height=15),
            
            ft.Text("Archivos recientes", size=12, color=colors.GREY_600),
            ft.Container(height=5),
            archivo_dropdown,
            
            ft.Container(height=20),
            ft.Divider(height=1, color=colors.GREY_400),
            ft.Container(height=15),
            
            # Información
            ft.Container(
                content=ft.Column([
                    ft.Row([
                        ft.Icon(icons.INFO_OUTLINE, size=18, color=colors.BLUE_700),
                        ft.Text("Información:", size=13, weight=ft.FontWeight.BOLD, color=colors.BLUE_700),
                    ], spacing=5),
                    ft.Container(height=8),
                    ft.Text("• Soporta CSV y Excel (.xlsx, .xlsm, .xls)", size=11, color=colors.GREY_700),
                    ft.Container(height=4),
                    ft.Text("• Selecciona archivos desde cualquier ubicación", size=11, color=colors.GREY_700),
                    ft.Container(height=4),
                    ft.Text("• Los resultados se guardan en output/", size=11, color=colors.GREY_700),
                    ft.Container(height=4),
                    ft.Text("• Se guarda historial de archivos recientes", size=11, color=colors.GREY_700),
                    ft.Container(height=4),
                    ft.Text("• Archivo de referencia: data/Formato_LCCHub.csv", size=11, color=colors.GREY_700),
                ]),
                bgcolor=colors.with_opacity(0.05, colors.BLUE_700),
                border=ft.border.all(1, colors.BLUE_300),
                border_radius=8,
                padding=12,
            ),
        ], spacing=0),
        padding=15,
        border=ft.border.all(1, colors.GREY_300),
        border_radius=10,
        width=280,
        bgcolor=colors.with_opacity(0.02, colors.GREY_900),
    )
