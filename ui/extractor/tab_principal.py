"""
Tab principal del extractor de datos
Ensambla todas las secciones y maneja el layout con logs
"""
import flet as ft
from flet_core import colors, icons


def crear_tab_extractor(
    seccion_combinada,
    seccion_columnas,
    seccion_filas,
    seccion_ordenar,
    seccion_limpiar,
    resultado_extractor,
    log_extractor
):
    """
    Crea el contenido completo del tab de extractor con sub-tabs
    Los logs están en un panel lateral derecho que se puede ocultar/mostrar
    """
    # Estado del panel de logs (visible/oculto)
    panel_logs_visible = {"visible": True}
    
    # Panel de logs lateral derecho
    panel_logs = ft.Container(
        content=ft.Column([
            ft.Text("📝 Logs", size=14, weight=ft.FontWeight.BOLD),
            ft.Container(height=5),
            log_extractor,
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
        
        btn_toggle_logs.update()
        panel_logs.update()
    
    btn_toggle_logs.on_click = toggle_logs
    
    # Área principal (izquierda) solo con sección combinada
    area_principal = ft.Container(
        content=ft.Column([
            ft.Row([
                ft.Text("🔍 Extraer Datos del Archivo", size=16, weight=ft.FontWeight.BOLD),
                ft.Container(expand=True),
                btn_toggle_logs,
            ]),
            ft.Text("Extrae datos filtrando por criterios y/o seleccionando columnas", size=12, color=colors.GREY_700),
            ft.Container(height=10),
            seccion_combinada,
            ft.Divider(height=15, thickness=2),
            resultado_extractor,
        ],
        spacing=0,
        scroll=ft.ScrollMode.AUTO,
        ),
        padding=20,
        expand=True,
    )
    
    # Layout con área principal a la izquierda y logs a la derecha
    return ft.Row([
        area_principal,
        panel_logs,
    ],
    expand=True,
    spacing=0,
    )
