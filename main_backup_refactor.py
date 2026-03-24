"""
Gestor de CSV LCC HUB
Aplicación principal
"""
import flet as ft
from flet_core import colors, icons
import os

# Importar utilidades de rutas
from utils.paths import get_assets_path, get_data_path, get_output_path

# Importar módulos de funcionalidad
from ordenar_columnas import ordenar_columnas
from comparador import comparar_csv, extraer_estructura, comparar_con_estructura, validar_limpieza_materias
from extractor import extraer_columnas, extraer_filas_por_criterio
from limpiador import limpiar_materias

# Importar utilidades de lectura/escritura de archivos
from utils.file_reader import leer_archivo_universal, guardar_archivo_universal, leer_csv_seguro

# Importar utilidades de storage
from utils.storage import (
    obtener_historial_archivos,
    guardar_en_historial,
    obtener_columnas_guardadas,
    guardar_columnas_extraer,
    obtener_criterios_guardados,
    guardar_criterios_busqueda
)

# Importar componentes de UI
from ui.columna_izquierda import (
    crear_columna_izquierda,
    crear_selector_archivo,
    crear_dropdown_historial
)
from ui.tabs import (
    crear_tab_comparar,
    crear_subtab_comparacion_referencia,
    crear_subtab_comparacion_estructura,
    crear_tab_limpiar,
    crear_tab_ordenar,
    crear_logs_area,
    crear_resultado_text,
    crear_tabs,
    crear_subtabs_herramientas,
    crear_columna_derecha
)
from ui.tab_extractor import (
    crear_campos_extractor,
    crear_campos_extractor_combinado,
    crear_seccion_combinada,
    crear_seccion_columnas,
    crear_seccion_filas,
    crear_seccion_ordenar,
    crear_seccion_limpiar,
    crear_tab_extractor
)
from ui.tab_buscador import crear_tab_buscador
from ui.tab_cargar_oficiales import crear_tab_cargar_oficiales

# Importar gestor de base de datos
from utils.database import DatabaseManager

# Importar handlers
from handlers.operaciones_basicas import (
    crear_handler_ordenar_moderno,
    crear_handler_limpiar,
    crear_handler_comparar_con_referencia,
    crear_handler_cargar_formato,
    crear_handler_usar_formato_default,
    crear_handler_comparar_con_estructura,
    crear_handler_ver_estructura
)
from handlers.extraccion import (
    crear_handler_extraer_columnas,
    crear_handler_extraer_filas,
    crear_handler_extraer_combinado
)

def main(page: ft.Page):
    # Configuración de la página
    page.title = "Gestor de Archivos LCC HUB"
    page.padding = 20
    
    # Inicializar gestor de base de datos
    db_manager = DatabaseManager()
    
    # Configurar icono de ventana (intentar ICO primero, luego PNG)
    # Windows prefiere .ico, otros sistemas prefieren .png
    try:
        page.window.icon = "icon_lcchub.ico"
    except:
        try:
            page.window.icon = "icon_lcchub.png"
        except:
            pass  # Si falla, usar icono por defecto
    
    # Luego configurar dimensiones
    page.window.width = 1200
    page.window.height = 700
    page.window.min_width = 1000
    page.window.min_height = 600
    
    # Forzar actualización de la ventana
    page.update()
    
    # Recuperar datos del almacenamiento
    historial_archivos = obtener_historial_archivos(page)
    columnas_guardadas = obtener_columnas_guardadas(page)
    criterios_guardados = obtener_criterios_guardados(page)
    
    # Estado de la aplicación - Textos para mostrar archivo seleccionado
    nombre_archivo_text = ft.Text(
        value="Ningún archivo seleccionado",
        size=14,
        weight=ft.FontWeight.BOLD,
        color=colors.GREY_600
    )
    ruta_archivo_text = ft.Text(
        value="",
        size=10,
        color=colors.GREY_500,
        italic=True
    )
    archivo_seleccionado = ft.Column([
        nombre_archivo_text,
        ruta_archivo_text,
    ], spacing=2)
    
    ruta_archivo_actual = {"path": ""}
    
    # Función para seleccionar de historial
    def seleccionar_de_historial(ruta):
        if ruta:
            ruta_archivo_actual["path"] = ruta
            nombre_archivo_text.value = f"📁 {os.path.basename(ruta)}"
            nombre_archivo_text.color = colors.GREEN_700
            ruta_archivo_text.value = os.path.dirname(ruta)
            ruta_archivo_text.color = colors.GREY_500
            page.update()
    
    # Función para actualizar dropdown
    def actualizar_dropdown_historial():
        if historial_archivos:
            # Crear opciones con formato personalizado
            opciones = []
            for ruta in historial_archivos:
                nombre_archivo = os.path.basename(ruta)
                opciones.append(
                    ft.dropdown.Option(
                        key=ruta,
                        text=f"{nombre_archivo}"
                    )
                )
            archivo_dropdown.options = opciones
            archivo_dropdown.visible = True
        else:
            archivo_dropdown.visible = False
        page.update()
    
    # Crear componentes de la columna izquierda
    archivo_dropdown = crear_dropdown_historial(historial_archivos, seleccionar_de_historial)
    
    selector_archivo, btn_seleccionar_archivo = crear_selector_archivo(
        page,
        ruta_archivo_actual,
        nombre_archivo_text,
        ruta_archivo_text,
        lambda ruta: guardar_en_historial(page, ruta, historial_archivos, actualizar_dropdown_historial)
    )
    
    actualizar_dropdown_historial()
    
    # Crear áreas de logs y resultados
    log_comparador = crear_logs_area()
    log_extractor = crear_logs_area()
    log_limpiar = crear_logs_area()
    log_ordenador = crear_logs_area()
    
    resultado_comparar = crear_resultado_text()
    resultado_extractor = crear_resultado_text()
    resultado_limpiar = crear_resultado_text()
    resultado_ordenar = crear_resultado_text()
    
    # ===============================================
    # COMPARADOR DE DIFERENCIAS - NUEVO SISTEMA
    # ===============================================
    
    # Estado para el modo de comparación con archivo de referencia
    ruta_archivo_referencia = {"path": ""}
    archivo_ref_text = ft.Text(
        value="No se ha seleccionado archivo de referencia",
        size=12,
        color=colors.GREY_600,
        italic=True
    )
    
    # Estado para el modo de comparación con estructura
    archivo_formato_text = ft.Text(
        value="No hay formato cargado",
        size=12,
        color=colors.GREY_600,
        italic=True
    )
    
    # Crear resultados separados para cada sub-tab
    resultado_comparar_ref = crear_resultado_text()
    resultado_comparar_estructura = crear_resultado_text()
    
    # Handler para seleccionar archivo de referencia
    def seleccionar_archivo_referencia(e: ft.FilePickerResultEvent):
        if e.files:
            ruta = e.files[0].path
            ruta_archivo_referencia["path"] = ruta
            archivo_ref_text.value = f"✅ {os.path.basename(ruta)}"
            archivo_ref_text.color = colors.BLUE_700
            page.update()
    
    picker_referencia = ft.FilePicker(on_result=seleccionar_archivo_referencia)
    page.overlay.append(picker_referencia)
    
    def btn_seleccionar_ref_click(e):
        picker_referencia.pick_files(
            dialog_title="Seleccionar archivo de referencia",
            allowed_extensions=["csv", "xlsx", "xls"],
            allow_multiple=False
        )
    
    # Crear handlers para comparación con referencia
    btn_comparar_con_ref_click = crear_handler_comparar_con_referencia(
        ruta_archivo_actual,
        ruta_archivo_referencia,
        resultado_comparar_ref,
        log_comparador,
        page,
        comparar_csv
    )
    
    # Crear handlers para comparación con estructura
    btn_cargar_formato_click = crear_handler_cargar_formato(
        archivo_formato_text,
        resultado_comparar_estructura,
        log_comparador,
        page,
        extraer_estructura
    )
    
    btn_usar_default_click = crear_handler_usar_formato_default(
        archivo_formato_text,
        resultado_comparar_estructura,
        log_comparador,
        page,
        extraer_estructura
    )
    
    btn_comparar_estructura_click = crear_handler_comparar_con_estructura(
        ruta_archivo_actual,
        resultado_comparar_estructura,
        log_comparador,
        page,
        comparar_con_estructura
    )
    
    btn_ver_estructura_click = crear_handler_ver_estructura(
        resultado_comparar_estructura,
        log_comparador,
        page
    )
    
    # ===============================================
    # FIN COMPARADOR DE DIFERENCIAS
    # ===============================================
    
    # Crear campos para extractor
    (columnas_extraer, expedientes_buscar, nombres_buscar, 
     nombre_archivo_extractor, formato_archivo_extractor, 
     ruta_guardado_extractor, picker_guardado_extractor) = crear_campos_extractor()
    (columnas_extraer_combo, criterios_busqueda_combo, nombre_archivo_combo, 
     formato_archivo_combo, ruta_guardado_combo, picker_guardado_combo,
     picker_criterios_combo) = crear_campos_extractor_combinado(
        columnas_guardadas,
        criterios_guardados
    )
    
    # Crear handler para ordenar (moderno)
    btn_ordenar_moderno_click = crear_handler_ordenar_moderno(
        ruta_archivo_actual,
        nombre_archivo_extractor,
        formato_archivo_extractor,
        ruta_guardado_extractor,
        resultado_extractor,
        log_extractor,
        page,
        ordenar_columnas
    )
    
    # Crear handler para limpiar datos
    btn_limpiar_click = crear_handler_limpiar(
        ruta_archivo_actual,
        nombre_archivo_extractor,
        formato_archivo_extractor,
        ruta_guardado_extractor,
        resultado_limpiar,
        log_limpiar,
        page,
        limpiar_materias
    )
    
    # Crear handlers para extracción
    btn_extraer_columnas_click = crear_handler_extraer_columnas(
        ruta_archivo_actual,
        columnas_extraer,
        nombre_archivo_extractor,
        formato_archivo_extractor,
        ruta_guardado_extractor,
        resultado_extractor,
        log_extractor,
        page,
        extraer_columnas
    )
    
    btn_extraer_filas_click = crear_handler_extraer_filas(
        ruta_archivo_actual,
        expedientes_buscar,
        nombres_buscar,
        nombre_archivo_extractor,
        formato_archivo_extractor,
        ruta_guardado_extractor,
        resultado_extractor,
        log_extractor,
        page,
        extraer_filas_por_criterio
    )
    
    btn_extraer_combinado_click = crear_handler_extraer_combinado(
        ruta_archivo_actual,
        columnas_extraer_combo,
        criterios_busqueda_combo,
        nombre_archivo_combo,
        formato_archivo_combo,
        ruta_guardado_combo,
        resultado_extractor,
        log_extractor,
        page,
        leer_archivo_universal,
        guardar_archivo_universal,
        guardar_columnas_extraer,
        guardar_criterios_busqueda
    )
    
    # Crear secciones del tab extractor
    seccion_combinada = crear_seccion_combinada(
        columnas_extraer_combo,
        criterios_busqueda_combo,
        nombre_archivo_combo,
        formato_archivo_combo,
        ruta_guardado_combo,
        picker_guardado_combo,
        picker_criterios_combo,
        btn_extraer_combinado_click,
        page
    )
    
    seccion_columnas = crear_seccion_columnas(
        columnas_extraer,
        nombre_archivo_extractor,
        formato_archivo_extractor,
        ruta_guardado_extractor,
        picker_guardado_extractor,
        btn_extraer_columnas_click,
        page
    )
    
    seccion_filas = crear_seccion_filas(
        expedientes_buscar,
        nombres_buscar,
        nombre_archivo_extractor,
        formato_archivo_extractor,
        ruta_guardado_extractor,
        picker_guardado_extractor,
        btn_extraer_filas_click,
        page
    )
    
    seccion_ordenar = crear_seccion_ordenar(
        nombre_archivo_extractor,
        formato_archivo_extractor,
        ruta_guardado_extractor,
        picker_guardado_extractor,
        btn_ordenar_moderno_click,
        page
    )
    
    seccion_limpiar = crear_seccion_limpiar(
        nombre_archivo_extractor,
        formato_archivo_extractor,
        ruta_guardado_extractor,
        picker_guardado_extractor,
        btn_limpiar_click,
        page
    )
    
    # Crear sub-tabs para comparación
    subtab_referencia = crear_subtab_comparacion_referencia(
        page,
        archivo_ref_text,
        btn_seleccionar_ref_click,
        btn_comparar_con_ref_click,
        resultado_comparar_ref,
    )
    
    subtab_estructura = crear_subtab_comparacion_estructura(
        page,
        archivo_formato_text,
        btn_cargar_formato_click,
        btn_usar_default_click,
        btn_comparar_estructura_click,
        btn_ver_estructura_click,
        resultado_comparar_estructura,
    )
    
    # Crear tabs de herramientas (las 3 operaciones: ordenar, limpiar, comparar)
    tab_comparar = crear_tab_comparar(
        subtab_referencia,
        subtab_estructura,
        log_comparador,
    )
    tab_extractor = crear_tab_extractor(
        seccion_combinada,
        seccion_columnas,
        seccion_filas,
        seccion_ordenar,
        None,  # Ya no incluimos seccion_limpiar aquí
        resultado_extractor,
        log_extractor
    )
    tab_ordenar = crear_tab_ordenar(seccion_ordenar, resultado_ordenar, log_ordenador)
    tab_limpiar = crear_tab_limpiar(seccion_limpiar, resultado_limpiar, log_limpiar)
    
    # Crear sub-tabs de herramientas (solo 3: ordenar, limpiar, comparar)
    subtabs_herramientas = ft.Tabs(
        selected_index=0,
        animation_duration=300,
        expand=True,
        tabs=[
            ft.Tab(
                text="Ordenar Columnas",
                icon=icons.SORT,
                content=tab_ordenar,
            ),
            ft.Tab(
                text="Limpiar Datos",
                icon=icons.CLEANING_SERVICES,
                content=tab_limpiar,
            ),
            ft.Tab(
                text="Comparar Diferencias",
                icon=icons.COMPARE_ARROWS,
                content=tab_comparar,
            ),
        ],
    )
    
    # Crear contenedor para el tab de herramientas
    tab_herramientas = ft.Container(
        content=subtabs_herramientas,
        padding=0,
        expand=True,
    )
    
    # Crear tabs principales
    tab_buscador = crear_tab_buscador(page, db_manager)
    tab_cargar_oficiales = crear_tab_cargar_oficiales(page, db_manager)
    
    # Crear tabs principales: Buscador, Extractor, Herramientas, Cargar archivo oficial
    tabs = ft.Tabs(
        selected_index=0,
        animation_duration=300,
        expand=True,
        tabs=[
            ft.Tab(
                text="Buscador",
                icon=icons.SEARCH,
                content=tab_buscador,
            ),
            ft.Tab(
                text="Extractor",
                icon=icons.FILTER_ALT,
                content=tab_extractor,
            ),
            ft.Tab(
                text="Herramientas",
                icon=icons.BUILD,
                content=tab_herramientas,
            ),
            ft.Tab(
                text="Cargar datos de archivo oficial",
                icon=icons.UPLOAD_FILE,
                content=tab_cargar_oficiales,
            ),
        ],
    )
    
    # Crear columna izquierda con selección de archivos
    columna_izquierda = ft.Container(
        content=ft.Column([
            ft.Row([
                ft.Icon(icons.FOLDER_OPEN, size=20, color=colors.ORANGE_700),
                ft.Text("Selección de Archivos", size=16, weight=ft.FontWeight.BOLD),
            ], spacing=8),
            
            ft.Container(height=15),
            
            # Botón de seleccionar archivo
            ft.ElevatedButton(
                "Seleccionar Archivo",
                icon=icons.UPLOAD_FILE,
                on_click=lambda e: selector_archivo.pick_files(
                    dialog_title="Seleccionar archivo",
                    allowed_extensions=["csv", "xlsx", "xls"],
                    allow_multiple=False
                ),
                style=ft.ButtonStyle(
                    color=colors.WHITE,
                    bgcolor=colors.BLUE_700,
                ),
                height=40,
                width=250,
            ),
            
            ft.Container(height=10),
            
            # Archivo seleccionado
            archivo_seleccionado,
            
            ft.Container(height=15),
            
            # Dropdown de archivos recientes
            ft.Text("Archivos recientes", size=12, color=colors.GREY_600),
            ft.Container(height=5),
            archivo_dropdown,
            
            ft.Container(height=20),
            ft.Divider(height=1, color=colors.GREY_400),
            ft.Container(height=15),
            
            # Información
            ft.Container(
                content=ft.Column([
                    ft.Row([
                        ft.Icon(icons.INFO_OUTLINE, size=18, color=colors.BLUE_700),
                        ft.Text("Información:", size=13, weight=ft.FontWeight.BOLD, color=colors.BLUE_700),
                    ], spacing=5),
                    ft.Container(height=8),
                    ft.Text("• Soporta CSV y Excel (.xlsx, .xlsm, .xls)", size=11, color=colors.GREY_700),
                    ft.Container(height=4),
                    ft.Text("• Selecciona archivos desde cualquier ubicación", size=11, color=colors.GREY_700),
                    ft.Container(height=4),
                    ft.Text("• Los resultados se guardan en output/", size=11, color=colors.GREY_700),
                    ft.Container(height=4),
                    ft.Text("• Se guarda historial de archivos recientes", size=11, color=colors.GREY_700),
                    ft.Container(height=4),
                    ft.Text("• Archivo de referencia: data/Formato_LCCHub.csv", size=11, color=colors.GREY_700),
                ]),
                bgcolor=colors.with_opacity(0.05, colors.BLUE_700),
                border=ft.border.all(1, colors.BLUE_300),
                border_radius=8,
                padding=12,
            ),
        ], spacing=0),
        padding=15,
        border=ft.border.all(1, colors.GREY_300),
        border_radius=10,
        width=280,
        bgcolor=colors.with_opacity(0.02, colors.GREY_900),
    )
    
    # Columna derecha con tabs
    columna_derecha = ft.Container(
        content=tabs,
        padding=10,
        border=ft.border.all(1, colors.GREY_300),
        border_radius=10,
        expand=True,
    )
    
    # Layout principal
    page.add(
        ft.Row([
            ft.Text(
                "🗂️ Gestor de Archivos LCC HUB",
                size=28,
                weight=ft.FontWeight.BOLD,
                color=colors.BLUE_700
            ),
        ]),
        ft.Divider(height=20, thickness=2),
        ft.Row(
            [columna_izquierda, columna_derecha],
            spacing=20,
            expand=True,
            vertical_alignment=ft.CrossAxisAlignment.START,
        )
    )

if __name__ == "__main__":
    # Usar la ruta correcta de assets para modo compilado
    from utils.paths import get_assets_path
    import os
    
    # Obtener ruta del icono
    icon_path = get_assets_path("icon_lcchub.png")
    
    # Verificar que existe
    if os.path.exists(icon_path):
        ft.app(
            target=main, 
            assets_dir=get_assets_path(),
            # Pasar el icono como parámetro
            view=ft.AppView.FLET_APP,
        )
    else:
        print(f"⚠️ Icono no encontrado en: {icon_path}")
        ft.app(target=main, assets_dir=get_assets_path())
