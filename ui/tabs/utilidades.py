"""
Utilidades compartidas para tabs
Componentes reutilizables como áreas de logs y resultados
"""
import flet as ft
from flet_core import colors, icons


def crear_logs_area():
    """
    Crea un área de texto para logs que se expande verticalmente
    
    Returns:
        TextField: Campo de texto multi-línea para logs
    """
    return ft.TextField(
        multiline=True,
        read_only=True,
        min_lines=12,
        max_lines=None,  # Sin límite máximo para que se expanda
        border_radius=10,
        expand=True,  # Se expande para llenar el espacio disponible
    )


def crear_resultado_text():
    """
    Crea un texto para mostrar resultados
    
    Returns:
        Text: Componente de texto para resultados
    """
    return ft.Text(value="", size=14, weight=ft.FontWeight.BOLD)


def crear_panel_logs_lateral(log_area, titulo="📝 Logs"):
    """
    Crea un panel de logs lateral derecho reutilizable con botón toggle
    
    Args:
        log_area: TextField o componente para mostrar logs
        titulo: Título del panel (default: "📝 Logs")
    
    Returns:
        tuple: (contenedor_principal, panel_logs, btn_toggle_logs)
    """
    # Estado del panel de logs (visible/oculto)
    panel_logs_visible = {"visible": True}
    
    # Panel de logs lateral derecho
    panel_logs = ft.Container(
        content=ft.Column([
            ft.Text(titulo, size=14, weight=ft.FontWeight.BOLD),
            ft.Container(height=5),
            log_area,
        ],
        expand=True,
        spacing=0,
        ),
        padding=15,
        border=ft.border.only(left=ft.BorderSide(2, colors.GREY_400)),
        width=400,
        expand=True,
        visible=True,
    )
    
    # Botón para mostrar/ocultar logs
    btn_toggle_logs = ft.IconButton(
        icon=icons.CHEVRON_RIGHT,
        tooltip="Ocultar logs",
        icon_size=20,
    )
    
    def toggle_logs(e):
        """Alterna la visibilidad del panel de logs"""
        panel_logs_visible["visible"] = not panel_logs_visible["visible"]
        panel_logs.visible = panel_logs_visible["visible"]
        
        if panel_logs_visible["visible"]:
            btn_toggle_logs.icon = icons.CHEVRON_RIGHT
            btn_toggle_logs.tooltip = "Ocultar logs"
        else:
            btn_toggle_logs.icon = icons.CHEVRON_LEFT
            btn_toggle_logs.tooltip = "Mostrar logs"
        
        e.page.update()
    
    btn_toggle_logs.on_click = toggle_logs
    
    return panel_logs, btn_toggle_logs
