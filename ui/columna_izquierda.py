"""
Componentes de UI para la columna izquierda (selección de archivos)
"""
import flet as ft
from flet_core import colors, icons
import os
from utils.notificaciones import mostrar_notificacion

def crear_columna_izquierda(
    btn_seleccionar_archivo,
    archivo_seleccionado,
    archivo_dropdown
):
    """
    Crea el contenedor de la columna izquierda con todos los controles
    
    Args:
        btn_seleccionar_archivo: Botón para seleccionar archivo
        archivo_seleccionado: Texto que muestra el archivo actual
        archivo_dropdown: Dropdown con historial
    
    Returns:
        Container con todos los componentes de la columna izquierda
    """
    return ft.Container(
        content=ft.Column([
            ft.Text("📁 Selección de Archivos", size=20, weight=ft.FontWeight.BOLD),
            ft.Divider(),
            btn_seleccionar_archivo,
            archivo_seleccionado,
            ft.Container(height=10),
            archivo_dropdown,
            ft.Divider(),
            ft.Container(
                content=ft.Column([
                    ft.Text("ℹ️ Información:", size=14, weight=ft.FontWeight.BOLD, color=colors.BLUE_700),
                    ft.Text("• Soporta CSV y Excel (.xlsx, .xlsm, .xls)", size=12, weight=ft.FontWeight.BOLD, color=colors.GREEN_700),
                    ft.Text("• Selecciona archivos desde cualquier ubicación", size=12),
                    ft.Text("• Los resultados se guardan en output/", size=12),
                    ft.Text("• Se guarda historial de archivos recientes", size=12),
                    ft.Text("• Archivo de referencia: data/Formato_LCCHub.csv", size=12),
                ]),
                padding=15,
                border=ft.border.all(2, colors.BLUE_300),
                border_radius=10,
                margin=ft.margin.only(top=20),
            ),
        ]),
        padding=20,
        border=ft.border.all(1, colors.GREY_300),
        border_radius=10,
        width=400,
    )

def crear_selector_archivo(page, ruta_archivo_actual, nombre_archivo_text, ruta_archivo_text, guardar_callback):
    """
    Crea el FilePicker y el botón de selección
    
    Args:
        page: Página de Flet
        ruta_archivo_actual: Diccionario con la ruta actual
        nombre_archivo_text: Texto para mostrar el nombre del archivo
        ruta_archivo_text: Texto para mostrar la ruta del archivo
        guardar_callback: Función para guardar en historial
    
    Returns:
        Tupla (selector_archivo, btn_seleccionar_archivo)
    """
    def resultado_selector_archivo(e: ft.FilePickerResultEvent):
        if e.files:
            ruta = e.files[0].path
            ruta_archivo_actual["path"] = ruta
            nombre_archivo_text.value = f"📁 {os.path.basename(ruta)}"
            nombre_archivo_text.color = colors.GREEN_700
            ruta_archivo_text.value = os.path.dirname(ruta)
            ruta_archivo_text.color = colors.GREY_500
            guardar_callback(ruta)
            
            # Notificación de carga exitosa
            mostrar_notificacion(
                page,
                f"Archivo cargado: {os.path.basename(ruta)}",
                tipo="success",
                duracion=2000
            )
            
            page.update()

    selector_archivo = ft.FilePicker(on_result=resultado_selector_archivo)
    page.overlay.append(selector_archivo)

    btn_seleccionar_archivo = ft.ElevatedButton(
        "Seleccionar Archivo",
        icon=icons.FOLDER_OPEN,
        on_click=lambda _: selector_archivo.pick_files(
            allowed_extensions=["csv", "xlsx", "xlsm", "xls"],
            dialog_title="Selecciona un archivo CSV o Excel"
        ),
        style=ft.ButtonStyle(
            color=colors.WHITE,
            bgcolor=colors.BLUE_600,
        ),
    )
    
    return selector_archivo, btn_seleccionar_archivo

def crear_dropdown_historial(historial_archivos, seleccionar_callback):
    """
    Crea el dropdown con el historial de archivos
    Muestra el nombre del archivo en grande y la ruta en pequeño
    
    Args:
        historial_archivos: Lista de rutas de archivos recientes
        seleccionar_callback: Función callback al seleccionar
    
    Returns:
        Dropdown configurado
    """
    import os
    
    # Crear opciones con formato personalizado
    opciones = []
    for ruta in historial_archivos:
        nombre_archivo = os.path.basename(ruta)
        directorio = os.path.dirname(ruta)
        
        # Crear la opción con el valor completo (ruta) pero texto personalizado
        opciones.append(
            ft.dropdown.Option(
                key=ruta,  # El valor real es la ruta completa
                text=f"{nombre_archivo}"  # Solo mostramos el nombre del archivo
            )
        )
    
    return ft.Dropdown(
        label="Archivos recientes",
        hint_text="Selecciona de tu historial",
        options=opciones,
        width=350,
        visible=len(historial_archivos) > 0,
        on_change=lambda e: seleccionar_callback(e.control.value)
    )

def crear_campo_salida(ultimo_archivo_salida, guardar_callback):
    """
    Crea el campo de texto para el archivo de salida
    
    Args:
        ultimo_archivo_salida: Valor inicial
        guardar_callback: Función para guardar el valor
    
    Returns:
        TextField configurado
    """
    return ft.TextField(
        label="Nombre del archivo de salida",
        hint_text="Ej: archivo_ordenado.csv",
        value=ultimo_archivo_salida,
        width=350,
        on_change=lambda e: guardar_callback(e.control.value)
    )
