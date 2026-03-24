"""
Tab de Ayuda - Documentación de la aplicación
Muestra guías y documentación en formato Markdown
"""
import flet as ft
from flet_core import colors, icons
from pathlib import Path


def crear_tab_ayuda(page):
    """
    Crea el tab de ayuda con documentación de la aplicación
    
    Args:
        page: Página de Flet
    
    Returns:
        Container con el contenido del tab de ayuda
    """
    
    # Índice de secciones de ayuda
    seccion_actual = {"nombre": "Inicio"}
    
    # Directorio de ayuda
    ayuda_dir = Path(__file__).parent.parent / "ayuda"
    
    # Área de contenido markdown
    contenido_markdown = ft.Markdown(
        value="",
        selectable=True,
        extension_set=ft.MarkdownExtensionSet.GITHUB_WEB,
        on_tap_link=lambda e: page.launch_url(e.data),
        expand=True,
    )
    
    # Contenedor scrollable para el markdown
    contenedor_contenido = ft.Container(
        content=ft.Column([
            contenido_markdown
        ], scroll=ft.ScrollMode.AUTO, expand=True),
        padding=20,
        expand=True,
    )
    
    # Diccionario para guardar referencias a los items del menú
    items_menu = {}
    
    def leer_markdown(nombre_archivo: str) -> str:
        """Lee el contenido de un archivo markdown"""
        try:
            archivo_path = ayuda_dir / f"{nombre_archivo}.md"
            if archivo_path.exists():
                with open(archivo_path, 'r', encoding='utf-8') as f:
                    return f.read()
            else:
                return f"# ⚠️ Error\n\nNo se encontró el archivo de ayuda: `{nombre_archivo}.md`"
        except Exception as e:
            return f"# ⚠️ Error\n\nError al leer el archivo de ayuda: {str(e)}"
    
    def cargar_seccion(nombre_seccion: str):
        """Carga el contenido de una sección desde archivo markdown"""
        seccion_actual["nombre"] = nombre_seccion
        
        # Mapeo de nombres de sección a archivos markdown
        archivos_md = {
            "Inicio": "inicio",
            "Buscador": "buscador",
            "Cargar Datos": "cargar_datos",
            "Comparar": "comparar",
            "Extractor": "extractor",
            "Limpiar": "limpiar",
            "Ordenar": "ordenar"
        }
        
        # Cargar contenido del archivo markdown correspondiente
        nombre_archivo = archivos_md.get(nombre_seccion, "inicio")
        contenido_markdown.value = leer_markdown(nombre_archivo)
        
        # Actualizar el fondo de todos los items del menú (solo si ya están en la página)
        if items_menu:
            for nombre, item in items_menu.items():
                if nombre == nombre_seccion:
                    item.bgcolor = colors.with_opacity(0.05, colors.BLUE)
                else:
                    item.bgcolor = None
                # Solo actualizar si el item ya está en la página
                try:
                    item.update()
                except:
                    pass  # Ignorar si aún no está en la página
        
        page.update()
    
    # Lista de secciones
    def crear_item_menu(nombre: str, icono: str, descripcion: str):
        """Crea un item del menú lateral"""
        def on_click(e):
            cargar_seccion(nombre)
        
        item = ft.Container(
            content=ft.Row([
                ft.Icon(icono, size=20, color=colors.BLUE_700),
                ft.Column([
                    ft.Text(nombre, size=14, weight=ft.FontWeight.BOLD),
                    ft.Text(descripcion, size=11, color=colors.GREY_600),
                ], spacing=2, tight=True),
            ], spacing=10),
            padding=10,
            ink=True,
            on_click=on_click,
            border_radius=8,
            bgcolor=colors.with_opacity(0.05, colors.BLUE) if seccion_actual["nombre"] == nombre else None,
        )
        
        # Guardar referencia al item
        items_menu[nombre] = item
        return item
    
    # Menú lateral con secciones
    menu_lateral = ft.Container(
        content=ft.Column([
            ft.Text("📚 Secciones", size=16, weight=ft.FontWeight.BOLD, color=colors.BLUE_700),
            ft.Divider(height=1),
            
            crear_item_menu("Inicio", icons.HOME, "Página principal"),
            
            ft.Container(height=10),
            ft.Text("🔍 Gestión de Datos", size=12, weight=ft.FontWeight.BOLD, color=colors.GREY_700),
            crear_item_menu("Buscador", icons.SEARCH, "Buscar y autorizar alumnos"),
            crear_item_menu("Cargar Datos", icons.UPLOAD_FILE, "Importar archivos oficiales"),
            
            ft.Container(height=10),
            ft.Text("🔧 Herramientas", size=12, weight=ft.FontWeight.BOLD, color=colors.GREY_700),
            crear_item_menu("Comparar", icons.COMPARE_ARROWS, "Comparar archivos"),
            crear_item_menu("Extractor", icons.FILTER_ALT, "Extraer datos"),
            crear_item_menu("Limpiar", icons.CLEANING_SERVICES, "Limpiar datos"),
            crear_item_menu("Ordenar", icons.SORT, "Ordenar columnas"),
            
        ], scroll=ft.ScrollMode.AUTO, spacing=5),
        width=250,
        padding=15,
        border=ft.border.only(right=ft.BorderSide(1, colors.GREY_300)),
    )
    
    # Layout principal
    layout = ft.Row([
        menu_lateral,
        contenedor_contenido,
    ], expand=True, spacing=0)
    
    # Cargar sección inicial
    cargar_seccion("Inicio")
    
    return ft.Container(
        content=layout,
        expand=True,
    )
