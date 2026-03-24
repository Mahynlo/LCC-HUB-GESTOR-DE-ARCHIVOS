"""
Tab de Buscador de Alumnos
Permite buscar alumnos y marcar si autorizaron el uso de datos personales
"""
import flet as ft
from flet_core import colors, icons
from utils.database import DatabaseManager
from .buscador.busqueda import crear_handler_busqueda
from .buscador.exportacion import crear_handler_exportar, crear_backup_automatico


def crear_tab_buscador(page, db_manager: DatabaseManager):
    """
    Crea el tab de buscador de alumnos
    
    Args:
        page: Página de Flet
        db_manager: Instancia de DatabaseManager
    
    Returns:
        Container con el contenido del tab
    """
    
    # Campo de búsqueda
    campo_busqueda = ft.TextField(
        label="Buscar por nombre o expediente",
        hint_text="Juan Perez o 12345678",
        prefix_icon=icons.SEARCH,
        border_radius=10,
        width=500,
        autofocus=True,
    )
    
    # Lista de resultados
    lista_resultados = ft.Column(
        spacing=5,
        scroll=ft.ScrollMode.AUTO,
    )
    
    # Contenedor de resultados
    contenedor_resultados = ft.Container(
        content=lista_resultados,
        border=ft.border.all(1, colors.GREY_300),
        border_radius=10,
        padding=15,
        height=400,
    )
    
    # Estadísticas
    texto_estadisticas = ft.Text("", size=12, color=colors.GREY_700)
    
    def actualizar_estadisticas():
        """Actualiza las estadísticas de la base de datos"""
        stats = db_manager.obtener_estadisticas()
        texto_estadisticas.value = (
            f"📊 Total: {stats['total_alumnos']} alumnos | "
            f"✅ Autorizados: {stats['autorizados']} | "
            f"❌ No autorizados: {stats['no_autorizados']}"
        )
        page.update()
    
    def crear_backup_silencioso():
        """Wrapper para crear backup automático silencioso"""
        crear_backup_automatico(
            page, 
            db_manager, 
            tipo_filtro="todos", 
            silencioso=True, 
            btn_backup_automatico=btn_backup_automatico
        )
    
    # Botón de backup (declarar primero para usarlo en callbacks)
    btn_backup_automatico = ft.IconButton(
        icon=icons.BACKUP,
        tooltip="Crear backup automático en storage/backup",
        icon_color=colors.PURPLE_700,
        icon_size=30,
    )
    
    # Configurar callback de backup después de crear el botón
    btn_backup_automatico.on_click = lambda e: crear_backup_automatico(
        page, db_manager, "todos", False, btn_backup_automatico
    )
    
    # Crear handler de búsqueda
    handler_busqueda = crear_handler_busqueda(
        page, 
        db_manager, 
        campo_busqueda, 
        lista_resultados,
        actualizar_estadisticas,
        crear_backup_silencioso
    )
    
    # Botón de búsqueda
    btn_buscar = ft.ElevatedButton(
        "Buscar",
        icon=icons.SEARCH,
        on_click=handler_busqueda,
        style=ft.ButtonStyle(
            color=colors.WHITE,
            bgcolor=colors.BLUE_700,
        ),
        height=40,
    )
    
    # Botones de exportar
    btn_exportar_autorizados = ft.ElevatedButton(
        "Exportar Autorizados",
        icon=icons.CHECK_CIRCLE,
        on_click=crear_handler_exportar(page, db_manager, "autorizados"),
        style=ft.ButtonStyle(
            color=colors.WHITE,
            bgcolor=colors.GREEN_700,
        ),
        height=40,
    )
    
    btn_exportar_no_autorizados = ft.ElevatedButton(
        "Exportar No Autorizados",
        icon=icons.CANCEL,
        on_click=crear_handler_exportar(page, db_manager, "no_autorizados"),
        style=ft.ButtonStyle(
            color=colors.WHITE,
            bgcolor=colors.ORANGE_700,
        ),
        height=40,
    )
    
    btn_exportar_todos = ft.ElevatedButton(
        "Exportar Todos (Backup)",
        icon=icons.DOWNLOAD,
        on_click=crear_handler_exportar(page, db_manager, "todos"),
        style=ft.ButtonStyle(
            color=colors.WHITE,
            bgcolor=colors.BLUE_700,
        ),
        height=40,
    )
    
    # Manejar búsqueda con Enter
    campo_busqueda.on_submit = handler_busqueda
    
    # Actualizar estadísticas al inicio
    actualizar_estadisticas()
    
    # Mensaje inicial
    lista_resultados.controls.append(
        ft.Container(
            content=ft.Column([
                ft.Icon(icons.SEARCH, size=64, color=colors.GREY_400),
                ft.Text(
                    "Buscador de alumnos",
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color=colors.GREY_700,
                ),
                ft.Text(
                    "Busca por nombre o expediente para ver y gestionar autorizaciones",
                    size=12,
                    color=colors.GREY_600,
                    text_align=ft.TextAlign.CENTER,
                ),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=10),
            alignment=ft.alignment.center,
            expand=True,
        )
    )
    
    # Layout del tab
    contenido = ft.Column([
        ft.Text("🔍 Buscador de Alumnos", size=20, weight=ft.FontWeight.BOLD),
        ft.Container(height=5),
        ft.Text(
            "Busca alumnos por nombre o expediente y gestiona quiénes autorizaron el uso de datos personales",
            size=13,
            color=colors.GREY_700,
        ),
        ft.Container(height=15),
        
        # Estadísticas
        texto_estadisticas,
        ft.Container(height=10),
        
        # Barra de búsqueda
        ft.Row([
            campo_busqueda,
            btn_buscar,
        ], spacing=10),
        
        ft.Container(height=10),
        
        # Botones de exportación
        ft.Row([
            ft.Text("Exportar:", weight=ft.FontWeight.BOLD, size=14),
            btn_exportar_autorizados,
            btn_exportar_no_autorizados,
            btn_exportar_todos,
            btn_backup_automatico,
        ], spacing=10, wrap=True),
        
        ft.Container(height=15),
        
        # Resultados
        contenedor_resultados,
    ], scroll=ft.ScrollMode.AUTO, expand=True)
    
    return ft.Container(
        content=contenido,
        padding=20,
        expand=True,
    )
    # Botón de backup (declarar primero para usarlo en callbacks)
    btn_backup_automatico = ft.IconButton(
        icon=icons.BACKUP,
        tooltip="Crear backup automático en storage/backup",
        icon_color=colors.PURPLE_700,
        icon_size=30,
    )
    
    # Configurar callback de backup después de crear el botón
    btn_backup_automatico.on_click = lambda e: crear_backup_automatico(
        page, db_manager, "todos", False, btn_backup_automatico
    )
    
    # Crear handler de búsqueda
    handler_busqueda = crear_handler_busqueda(
        page, 
        db_manager, 
        campo_busqueda, 
        lista_resultados,
        actualizar_estadisticas,
        crear_backup_silencioso
    )
    
    # Botón de búsqueda
    btn_buscar = ft.ElevatedButton(
        "Buscar",
        icon=icons.SEARCH,
        on_click=handler_busqueda,
        style=ft.ButtonStyle(
            color=colors.WHITE,
            bgcolor=colors.BLUE_700,
        ),
        height=40,
    )
    
    # Botones de exportar
    btn_exportar_autorizados = ft.ElevatedButton(
        "Exportar Autorizados",
        icon=icons.CHECK_CIRCLE,
        on_click=crear_handler_exportar(page, db_manager, "autorizados"),
        style=ft.ButtonStyle(
            color=colors.WHITE,
            bgcolor=colors.GREEN_700,
        ),
        height=40,
    )
    
    btn_exportar_no_autorizados = ft.ElevatedButton(
        "Exportar No Autorizados",
        icon=icons.CANCEL,
        on_click=crear_handler_exportar(page, db_manager, "no_autorizados"),
        style=ft.ButtonStyle(
            color=colors.WHITE,
            bgcolor=colors.ORANGE_700,
        ),
        height=40,
    )
    
    btn_exportar_todos = ft.ElevatedButton(
        "Exportar Todos (Backup)",
        icon=icons.DOWNLOAD,
        on_click=crear_handler_exportar(page, db_manager, "todos"),
        style=ft.ButtonStyle(
            color=colors.WHITE,
            bgcolor=colors.BLUE_700,
        ),
        height=40,
    )
    
    # Manejar búsqueda con Enter
    campo_busqueda.on_submit = handler_busqueda