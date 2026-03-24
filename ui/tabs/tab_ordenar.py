"""
Tab de ordenar columnas
Componente UI para la operación de ordenamiento de columnas
"""
import flet as ft
from .utilidades import crear_panel_logs_lateral


def crear_tab_ordenar(seccion_ordenar, resultado_ordenar, log_ordenador):
    """
    Crea el contenido del tab de ordenar columnas con logs en panel lateral derecho
    
    Args:
        seccion_ordenar: Contenido de la sección de ordenar
        resultado_ordenar: Text para resultados
        log_ordenador: TextField para logs
    
    Returns:
        Container: Componente del tab de ordenar
    """
    # Crear panel de logs lateral
    panel_logs, btn_toggle_logs = crear_panel_logs_lateral(log_ordenador, "📝 Logs")
    
    # Contenido principal (sección de ordenar + resultado)
    contenido_principal = ft.Container(
        content=ft.Column([
            seccion_ordenar,
            ft.Container(height=10),
            resultado_ordenar,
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
