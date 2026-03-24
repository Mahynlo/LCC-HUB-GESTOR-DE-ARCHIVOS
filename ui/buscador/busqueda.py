"""
Módulo de Búsqueda
Lógica de búsqueda y presentación de resultados
"""
import flet as ft
from flet_core import colors, icons
from .tarjeta_alumno import crear_tarjeta_alumno


def realizar_busqueda(page, db_manager, campo_busqueda, lista_resultados, 
                     actualizar_estadisticas_callback, crear_backup_callback):
    """Realiza la búsqueda de alumnos y muestra resultados
    
    Args:
        page: Página de Flet
        db_manager: Instancia de DatabaseManager
        campo_busqueda: Campo de texto con la query
        lista_resultados: Columna donde mostrar resultados
        actualizar_estadisticas_callback: Función para actualizar estadísticas
        crear_backup_callback: Función para crear backup automático
    """
    query = campo_busqueda.value.strip()
    
    # Limpiar resultados anteriores
    lista_resultados.controls.clear()
    
    if not query:
        lista_resultados.controls.append(
            ft.Text(
                "Ingresa un nombre o expediente para buscar",
                size=14,
                color=colors.GREY_600,
                text_align=ft.TextAlign.CENTER,
            )
        )
        page.update()
        return
    
    # Buscar en la base de datos
    resultados = db_manager.buscar_alumnos(query)
    
    if not resultados:
        lista_resultados.controls.append(
            ft.Container(
                content=ft.Column([
                    ft.Icon(icons.SEARCH_OFF, size=48, color=colors.GREY_400),
                    ft.Text(
                        "No se encontraron coincidencias",
                        size=14,
                        color=colors.GREY_600,
                    ),
                    ft.Text(
                        f'Búsqueda: "{query}"',
                        size=12,
                        color=colors.GREY_500,
                    ),
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=10),
                alignment=ft.alignment.center,
                padding=30,
            )
        )
    else:
        # Mostrar resultados
        lista_resultados.controls.append(
            ft.Text(
                f"Se encontraron {len(resultados)} coincidencia(s)",
                size=12,
                color=colors.GREY_700,
                weight=ft.FontWeight.BOLD,
            )
        )
        lista_resultados.controls.append(ft.Container(height=5))
        
        for expediente, nombre, autorizado in resultados:
            lista_resultados.controls.append(
                crear_tarjeta_alumno(
                    page, 
                    db_manager, 
                    expediente, 
                    nombre, 
                    bool(autorizado),
                    actualizar_estadisticas_callback,
                    crear_backup_callback
                )
            )
    
    page.update()


def crear_handler_busqueda(page, db_manager, campo_busqueda, lista_resultados,
                          actualizar_estadisticas_callback, crear_backup_callback):
    """Crea un handler para el evento de búsqueda
    
    Args:
        page: Página de Flet
        db_manager: Instancia de DatabaseManager
        campo_busqueda: Campo de texto con la query
        lista_resultados: Columna donde mostrar resultados
        actualizar_estadisticas_callback: Función para actualizar estadísticas
        crear_backup_callback: Función para crear backup automático
    
    Returns:
        Función handler para el evento on_click/on_submit
    """
    def handler(e):
        realizar_busqueda(
            page, 
            db_manager, 
            campo_busqueda, 
            lista_resultados,
            actualizar_estadisticas_callback,
            crear_backup_callback
        )
    
    return handler
