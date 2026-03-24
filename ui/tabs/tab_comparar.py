"""
Tab de comparar archivos
Componente UI para las operaciones de comparación (con archivo de referencia y con estructura)
"""
import flet as ft
from flet_core import colors, icons
from .utilidades import crear_panel_logs_lateral


def crear_subtab_comparacion_referencia(
    page,
    archivo_ref_text,
    btn_seleccionar_ref_click,
    btn_comparar_click,
    resultado_comparar,
):
    """
    Crea el sub-tab para comparar con archivo de referencia
    
    Args:
        page: Página de Flet
        archivo_ref_text: Text para mostrar archivo de referencia seleccionado
        btn_seleccionar_ref_click: Handler para seleccionar archivo de referencia
        btn_comparar_click: Handler para comparar
        resultado_comparar: Text para mostrar resultado
    
    Returns:
        Container: Componente del sub-tab de comparación con referencia
    """
    contenido = ft.Column([
        ft.Text("📄 Comparación con Archivo de Referencia", size=16, weight=ft.FontWeight.BOLD),
        ft.Container(height=5),
        ft.Text(
            "Compara el archivo seleccionado (izquierda) con otro archivo de referencia",
            size=12,
            color=colors.GREY_700
        ),
        ft.Container(height=15),
        
        # Sección: Archivo de referencia
        ft.Container(
            content=ft.Column([
                ft.Text("Archivo de Referencia", size=14, weight=ft.FontWeight.BOLD),
                ft.Container(height=5),
                ft.ElevatedButton(
                    "Seleccionar Archivo de Referencia",
                    icon=icons.UPLOAD_FILE,
                    on_click=btn_seleccionar_ref_click,
                    style=ft.ButtonStyle(
                        color=colors.WHITE,
                        bgcolor=colors.BLUE_700,
                    ),
                    height=40,
                ),
                ft.Container(height=8),
                archivo_ref_text,
            ]),
            bgcolor=colors.with_opacity(0.05, colors.BLUE_700),
            border_radius=10,
            padding=15,
        ),
        
        ft.Container(height=15),
        
        # Botón de comparación
        ft.ElevatedButton(
            "Comparar Archivos",
            icon=icons.COMPARE_ARROWS,
            on_click=btn_comparar_click,
            style=ft.ButtonStyle(
                color=colors.WHITE,
                bgcolor=colors.GREEN_700,
            ),
            height=45,
            width=240,
        ),
        
        ft.Container(height=15),
        resultado_comparar,
    ], scroll=ft.ScrollMode.AUTO, expand=True)
    
    return ft.Container(
        content=contenido,
        padding=15,
        expand=True,
    )


def crear_subtab_comparacion_estructura(
    page,
    archivo_formato_text,
    btn_cargar_formato_click,
    btn_usar_default_click,
    btn_comparar_estructura_click,
    btn_ver_estructura_click,
    resultado_comparar,
):
    """
    Crea el sub-tab para comparar con estructura guardada
    
    Args:
        page: Página de Flet
        archivo_formato_text: Text para mostrar archivo de formato cargado
        btn_cargar_formato_click: Handler para cargar archivo de formato
        btn_usar_default_click: Handler para usar formato por defecto
        btn_comparar_estructura_click: Handler para comparar con estructura
        btn_ver_estructura_click: Handler para ver estructura cargada
        resultado_comparar: Text para mostrar resultado
    
    Returns:
        Container: Componente del sub-tab de comparación con estructura
    """
    contenido = ft.Column([
        ft.Text("💾 Comparación con Estructura de Archivo", size=16, weight=ft.FontWeight.BOLD),
        ft.Container(height=5),
        ft.Text(
            "Compara contra la estructura de un formato sin necesitar el archivo original",
            size=12,
            color=colors.GREY_700
        ),
        ft.Container(height=15),
        
        # Sección: Gestión del formato
        ft.Container(
            content=ft.Column([
                ft.Text("Formato de Referencia", size=14, weight=ft.FontWeight.BOLD),
                ft.Container(height=8),
                
                ft.Row([
                    ft.ElevatedButton(
                        "Usar Formato_LCCHub.csv",
                        icon=icons.STAR,
                        on_click=btn_usar_default_click,
                        style=ft.ButtonStyle(
                            color=colors.WHITE,
                            bgcolor=colors.INDIGO_700,
                        ),
                        height=40,
                        expand=True,
                    ),
                    ft.ElevatedButton(
                        "Cargar Otro Formato",
                        icon=icons.UPLOAD_FILE,
                        on_click=btn_cargar_formato_click,
                        style=ft.ButtonStyle(
                            color=colors.WHITE,
                            bgcolor=colors.BLUE_700,
                        ),
                        height=40,
                        expand=True,
                    ),
                ], spacing=10),
                
                ft.Container(height=10),
                archivo_formato_text,
                
                ft.Container(height=10),
                ft.ElevatedButton(
                    "Ver Estructura Cargada",
                    icon=icons.VISIBILITY,
                    on_click=btn_ver_estructura_click,
                    style=ft.ButtonStyle(
                        color=colors.WHITE,
                        bgcolor=colors.TEAL_700,
                    ),
                    height=35,
                    width=220,
                ),
            ]),
            bgcolor=colors.with_opacity(0.05, colors.INDIGO_700),
            border_radius=10,
            padding=15,
        ),
        
        ft.Container(height=15),
        
        # Botón de comparación
        ft.ElevatedButton(
            "Comparar con Estructura",
            icon=icons.COMPARE_ARROWS,
            on_click=btn_comparar_estructura_click,
            style=ft.ButtonStyle(
                color=colors.WHITE,
                bgcolor=colors.GREEN_700,
            ),
            height=45,
            width=240,
        ),
        
        ft.Container(height=15),
        resultado_comparar,
    ], scroll=ft.ScrollMode.AUTO, expand=True)
    
    return ft.Container(
        content=contenido,
        padding=15,
        expand=True,
    )


def crear_tab_comparar(
    subtab_referencia,
    subtab_estructura,
    log_comparador,
):
    """
    Crea el contenido del tab de comparar con dos sub-tabs y logs a la derecha
    
    Args:
        subtab_referencia: Contenido del sub-tab de comparación con archivo
        subtab_estructura: Contenido del sub-tab de comparación con estructura
        log_comparador: TextField para logs
    
    Returns:
        Container: Componente del tab de comparar completo
    """
    # Crear panel de logs lateral
    panel_logs, btn_toggle_logs = crear_panel_logs_lateral(log_comparador, "📝 Logs")
    
    # Sub-tabs para los dos modos de comparación
    subtabs = ft.Tabs(
        selected_index=0,
        animation_duration=300,
        expand=True,
        tabs=[
            ft.Tab(
                text="Archivo de Referencia",
                icon=icons.DESCRIPTION,
                content=subtab_referencia,
            ),
            ft.Tab(
                text="Estructura de Formato",
                icon=icons.ACCOUNT_TREE,
                content=subtab_estructura,
            ),
        ],
    )
    
    # Contenido principal (subtabs)
    contenido_principal = ft.Container(
        content=subtabs,
        padding=0,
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
