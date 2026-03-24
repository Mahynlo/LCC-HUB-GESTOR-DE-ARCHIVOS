"""
Tab de limpiar datos
Componente UI para la operación de limpieza de datos
"""
import flet as ft
from .utilidades import crear_panel_logs_lateral


def crear_tab_limpiar(seccion_limpiar, resultado_limpiar, log_limpiar):
    """
    Crea el contenido del tab de limpiar datos con logs en panel lateral derecho
    
    Args:
        seccion_limpiar: Contenido de la sección de limpiar
        resultado_limpiar: Text para resultados
        log_limpiar: TextField para logs
    
    Returns:
        Container: Componente del tab de limpiar
    """
    # Crear panel de logs lateral
    panel_logs, btn_toggle_logs = crear_panel_logs_lateral(log_limpiar, "📝 Logs")
    
    # Contenido principal (sección de limpiar + resultado)
    contenido_principal = ft.Container(
        content=ft.Column([
            seccion_limpiar,
            ft.Container(height=10),
            resultado_limpiar,
        ], scroll=ft.ScrollMode.AUTO, expand=True),
        padding=15,
        expand=True,
    )
    
    # Layout con contenido principal y panel de logs
    return ft.Container(
        content=ft.Row([
            contenido_principal,
            btn_toggle_logs,
            panel_logs,
        ],
        expand=True,
        spacing=0,
        ),
        padding=0,
        expand=True,
    )
