"""
Utilidades para notificaciones mejoradas en la aplicación
"""
import flet as ft
from flet_core import colors, icons


def mostrar_notificacion(page, mensaje, tipo="info", duracion=3000):
    """
    Muestra una notificación mejorada con icono y colores según el tipo
    
    Args:
        page: Página de Flet
        mensaje: Texto del mensaje
        tipo: Tipo de notificación ("success", "error", "warning", "info")
        duracion: Duración en milisegundos (default: 3000)
    
    Nota: No llama a page.update() automáticamente. El caller debe hacerlo.
    """
    # Configuración según el tipo
    config = {
        "success": {
            "icon": icons.CHECK_CIRCLE_ROUNDED,
            "color": colors.GREEN_700,
            "icon_color": colors.WHITE,
        },
        "error": {
            "icon": icons.ERROR_ROUNDED,
            "color": colors.RED_700,
            "icon_color": colors.WHITE,
        },
        "warning": {
            "icon": icons.WARNING_ROUNDED,
            "color": colors.ORANGE_700,
            "icon_color": colors.WHITE,
        },
        "info": {
            "icon": icons.INFO_ROUNDED,
            "color": colors.BLUE_700,
            "icon_color": colors.WHITE,
        },
    }
    
    # Obtener configuración
    conf = config.get(tipo, config["info"])
    
    # Crear snackbar mejorado
    snackbar = ft.SnackBar(
        content=ft.Row([
            ft.Icon(conf["icon"], color=conf["icon_color"], size=22),
            ft.Container(width=10),
            ft.Text(
                mensaje,
                color=colors.WHITE,
                size=14,
                weight=ft.FontWeight.W_500,
            ),
        ]),
        bgcolor=conf["color"],
        behavior=ft.SnackBarBehavior.FLOATING,
        duration=duracion,
        action="CERRAR",
        action_color=colors.WHITE,
    )
    page.overlay.append(snackbar)
    snackbar.open = True



def mostrar_notificacion_con_detalles(page, titulo, detalles, tipo="info", duracion=4000):
    """
    Muestra una notificación con título y detalles adicionales
    
    Args:
        page: Página de Flet
        titulo: Título principal
        detalles: Texto de detalles (lista o string)
        tipo: Tipo de notificación ("success", "error", "warning", "info")
        duracion: Duración en milisegundos (default: 4000)
    
    Nota: No llama a page.update() automáticamente. El caller debe hacerlo.
    """
    # Configuración según el tipo
    config = {
        "success": {
            "icon": icons.CHECK_CIRCLE_ROUNDED,
            "color": colors.GREEN_700,
        },
        "error": {
            "icon": icons.ERROR_ROUNDED,
            "color": colors.RED_700,
        },
        "warning": {
            "icon": icons.WARNING_ROUNDED,
            "color": colors.ORANGE_700,
        },
        "info": {
            "icon": icons.INFO_ROUNDED,
            "color": colors.BLUE_700,
        },
    }
    
    conf = config.get(tipo, config["info"])
    
    # Construir texto de detalles
    if isinstance(detalles, list):
        texto_detalles = "\n".join(f"• {d}" for d in detalles)
    else:
        texto_detalles = str(detalles)
    
    # Crear snackbar con detalles
    snackbar = ft.SnackBar(
        content=ft.Row([
            ft.Icon(conf["icon"], color=colors.WHITE, size=24),
            ft.Container(width=10),
            ft.Column([
                ft.Text(
                    titulo,
                    color=colors.WHITE,
                    size=15,
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Text(
                    texto_detalles,
                    color=colors.WHITE70,
                    size=12,
                ),
            ], spacing=2, tight=True),
        ], alignment=ft.MainAxisAlignment.START),
        bgcolor=conf["color"],
        behavior=ft.SnackBarBehavior.FLOATING,
        duration=duracion,
        action="OK",
        action_color=colors.WHITE,
    )
    page.overlay.append(snackbar)
    snackbar.open = True

