"""
Módulo de Tarjeta de Alumno
Componente visual para mostrar información de cada alumno
"""
import flet as ft
from flet_core import colors, icons
from utils.notificaciones import mostrar_notificacion


def crear_tarjeta_alumno(page, db_manager, expediente: str, nombre: str, autorizado: bool, 
                         actualizar_estadisticas_callback, crear_backup_callback):
    """
    Crea una tarjeta para mostrar un alumno en los resultados
    
    Args:
        page: Página de Flet
        db_manager: Instancia de DatabaseManager
        expediente: Expediente del alumno
        nombre: Nombre del alumno
        autorizado: Si el alumno está autorizado o no
        actualizar_estadisticas_callback: Función para actualizar estadísticas
        crear_backup_callback: Función para crear backup automático
    
    Returns:
        Container con la tarjeta del alumno
    """
    # Estado mutable para rastrear el estado actual
    estado_actual = {"autorizado": autorizado}
    
    def on_toggle_autorizacion(e):
        """Handler para cambiar el estado de autorización"""
        nuevo_estado = not estado_actual["autorizado"]
        if db_manager.establecer_autorizacion(expediente, nuevo_estado):
            # Actualizar el estado interno
            estado_actual["autorizado"] = nuevo_estado
            # Actualizar el ícono y color del botón
            if nuevo_estado:
                btn_toggle.icon = icons.REMOVE_CIRCLE
                btn_toggle.text = "Quitar"
                btn_toggle.style.bgcolor = colors.RED_700
                estado_icon.name = icons.CHECK_CIRCLE
                estado_icon.color = colors.GREEN_700
                estado_text.value = "Autorizado"
                estado_text.color = colors.GREEN_700
                
                # Notificación de autorización
                mostrar_notificacion(
                    page,
                    f"✅ {nombre} marcado como autorizado",
                    tipo="success",
                    duracion=2000
                )
            else:
                btn_toggle.icon = icons.ADD_CIRCLE
                btn_toggle.text = "Añadir"
                btn_toggle.style.bgcolor = colors.GREEN_700
                estado_icon.name = icons.CANCEL
                estado_icon.color = colors.RED_700
                estado_text.value = "No autorizado"
                estado_text.color = colors.RED_700
                
                # Notificación de desautorización
                mostrar_notificacion(
                    page,
                    f"❌ {nombre} removido de autorizados",
                    tipo="info",
                    duracion=2000
                )
            
            actualizar_estadisticas_callback()
            
            # Crear backup automático después de cada cambio (silencioso)
            crear_backup_callback()
            
            page.update()
        else:
            # Mostrar error si no se pudo actualizar
            mostrar_notificacion(
                page,
                f"Error al actualizar autorización de {nombre}",
                tipo="error"
            )
            page.update()
    
    # Ícono y texto de estado
    estado_icon = ft.Icon(
        icons.CHECK_CIRCLE if autorizado else icons.CANCEL,
        color=colors.GREEN_700 if autorizado else colors.RED_700,
        size=20,
    )
    
    estado_text = ft.Text(
        "Autorizado" if autorizado else "No autorizado",
        size=12,
        color=colors.GREEN_700 if autorizado else colors.RED_700,
        weight=ft.FontWeight.BOLD,
    )
    
    # Botón para añadir/quitar
    btn_toggle = ft.ElevatedButton(
        text="Quitar" if autorizado else "Añadir",
        icon=icons.REMOVE_CIRCLE if autorizado else icons.ADD_CIRCLE,
        on_click=on_toggle_autorizacion,
        style=ft.ButtonStyle(
            color=colors.WHITE,
            bgcolor=colors.RED_700 if autorizado else colors.GREEN_700,
        ),
        height=35,
    )
    
    # Tarjeta del alumno
    return ft.Container(
        content=ft.Row([
            # Información del alumno
            ft.Column([
                ft.Text(nombre, size=14, weight=ft.FontWeight.BOLD),
                ft.Text(f"Expediente: {expediente}", size=12, color=colors.GREY_700),
            ], spacing=2, expand=True),
            
            # Estado
            ft.Row([
                estado_icon,
                estado_text,
            ], spacing=5),
            
            # Botón
            btn_toggle,
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        bgcolor=colors.with_opacity(0.05, colors.BLUE_700 if autorizado else colors.GREY_700),
        border=ft.border.all(1, colors.BLUE_300 if autorizado else colors.GREY_300),
        border_radius=8,
        padding=12,
    )
