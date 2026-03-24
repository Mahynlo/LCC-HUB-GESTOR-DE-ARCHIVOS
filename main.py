"""
Gestor de CSV LCC HUB
Aplicación principal - Versión refactorizada
"""
import flet as ft
from flet_core import colors, icons

from utils.paths import get_assets_path
from app import inicializar_estado, crear_columna_izquierda_app, crear_tabs_principales


def main(page: ft.Page):
    """
    Función principal de la aplicación
    Orquesta la inicialización y construcción de la UI
    """
    # ===== CONFIGURACIÓN DE LA PÁGINA =====
    page.title = "Gestor de Archivos LCC HUB"
    page.padding = 20
    
    # Configurar icono de ventana
    try:
        page.window.icon = "icon_lcchub.ico"
    except:
        try:
            page.window.icon = "icon_lcchub.png"
        except:
            pass  # Usar icono por defecto si falla
    
    # Configurar dimensiones de ventana
    page.window.width = 1200
    page.window.height = 700
    page.window.min_width = 1000
    page.window.min_height = 600
    page.update()
    
    # ===== INICIALIZAR ESTADO DE LA APLICACIÓN =====
    estado = inicializar_estado(page)
    
    # ===== CREAR COMPONENTES PRINCIPALES =====
    columna_izquierda = crear_columna_izquierda_app(page, estado)
    tabs_principales = crear_tabs_principales(page, estado)
    
    # ===== CONSTRUIR LAYOUT PRINCIPAL =====
    # Contenedor de tabs
    columna_derecha = ft.Container(
        content=tabs_principales,
        padding=10,
        border=ft.border.all(1, colors.GREY_300),
        border_radius=10,
        expand=True,
    )
    
    # Layout principal
    page.add(
        # Título
        ft.Row([
            ft.Text(
                "🗂️ Gestor de Archivos LCC HUB",
                size=28,
                weight=ft.FontWeight.BOLD,
                color=colors.BLUE_700
            ),
        ]),
        # Separador
        ft.Divider(height=20, thickness=2),
        # Contenido principal (columna izquierda + columna derecha)
        ft.Row(
            [columna_izquierda, columna_derecha],
            spacing=20,
            expand=True,
            vertical_alignment=ft.CrossAxisAlignment.START,
        )
    )


if __name__ == "__main__":
    import os
    
    # Obtener ruta del icono
    icon_path = get_assets_path("icon_lcchub.png")
    
    # Iniciar aplicación
    if os.path.exists(icon_path):
        ft.app(
            target=main,
            assets_dir=get_assets_path(),
            view=ft.AppView.FLET_APP,
        )
    else:
        print(f"⚠️ Icono no encontrado en: {icon_path}")
        ft.app(target=main, assets_dir=get_assets_path())
