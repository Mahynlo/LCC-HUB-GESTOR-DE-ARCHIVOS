"""
Secciones de UI para diferentes tipos de extracción
Cada sección representa un modo de extracción diferente
"""
import flet as ft
from flet_core import colors, icons
from .handlers_carga import crear_handler_cargar_desde_bd, crear_handler_cargar_desde_archivo


def crear_seccion_combinada(
    columnas_extraer_combo,
    criterios_busqueda_combo,
    nombre_archivo_combo,
    formato_archivo_combo,
    ruta_guardado_combo,
    picker_guardado_combo,
    picker_criterios_combo,
    btn_extraer_combinado_click,
    page
):
    """Crea la sección de extracción combinada como contenido de sub-tab"""
    
    # Cargar última carpeta guardada
    ultima_carpeta = page.client_storage.get("ultima_carpeta_extractor_combinado")
    if ultima_carpeta:
        ruta_guardado_combo.value = ultima_carpeta
    
    # Función para manejar la selección de carpeta
    def on_carpeta_seleccionada(e: ft.FilePickerResultEvent):
        if e.path:
            ruta_guardado_combo.value = e.path + "/"
            # Guardar en client storage para persistir entre sesiones
            page.client_storage.set("ultima_carpeta_extractor_combinado", e.path + "/")
            page.update()
    
    # Crear FilePicker para cargar criterios
    handler_archivo = crear_handler_cargar_desde_archivo(page, criterios_busqueda_combo)
    picker_criterios = ft.FilePicker(on_result=handler_archivo)
    picker_criterios_combo["picker"] = picker_criterios
    page.overlay.append(picker_criterios)
    
    # Crear FilePicker para seleccionar carpeta con directorio inicial
    picker = ft.FilePicker(on_result=on_carpeta_seleccionada)
    picker_guardado_combo["picker"] = picker
    page.overlay.append(picker)
    
    # Crear handlers
    handler_bd = crear_handler_cargar_desde_bd(page, criterios_busqueda_combo)
    
    # Botón para cargar criterios desde archivo
    btn_cargar_criterios = ft.ElevatedButton(
        "Cargar desde archivo",
        icon=icons.UPLOAD_FILE,
        on_click=lambda _: picker_criterios.pick_files(
            dialog_title="Selecciona archivo con expedientes y nombres",
            allowed_extensions=["csv", "xlsx", "xlsm", "xls"],
            allow_multiple=False
        ),
        style=ft.ButtonStyle(
            color=colors.WHITE,
            bgcolor=colors.BLUE_700,
        ),
        height=40,
    )
    
    # Botón para cargar solo alumnos autorizados desde la base de datos
    btn_cargar_autorizados = ft.ElevatedButton(
        "Cargar autorizados (Base de datos)",
        icon=icons.CHECK_CIRCLE,
        on_click=handler_bd,
        style=ft.ButtonStyle(
            color=colors.WHITE,
            bgcolor=colors.GREEN_700,
        ),
        height=40,
        tooltip="Carga solo los alumnos que autorizaron el uso de sus datos personales"
    )
    
    # Botón para abrir el selector de carpeta
    btn_seleccionar_carpeta = ft.IconButton(
        icon=icons.FOLDER_OPEN,
        tooltip="Seleccionar carpeta de destino",
        on_click=lambda _: picker.get_directory_path(dialog_title="Selecciona carpeta de destino"),
    )
    
    return ft.Container(
        content=ft.Column([
            ft.Text("Filtra filas Y selecciona columnas en un solo paso", size=12, color=colors.GREY_700),
            ft.Container(height=10),
            columnas_extraer_combo,
            criterios_busqueda_combo,
            ft.Row([
                btn_cargar_criterios,
                btn_cargar_autorizados,
            ], spacing=10),
            ft.Container(
                content=ft.Column([
                    ft.Text("💡 Cómo ingresar criterios:", size=11, weight=ft.FontWeight.BOLD),
                    ft.Text("⚠️ La búsqueda se realiza SOLO por EXPEDIENTE", size=11, color=colors.ORANGE_700, weight=ft.FontWeight.BOLD),
                    ft.Text("   → El NOMBRE es solo informativo/referencia", size=9, color=colors.GREY_600),
                    ft.Container(height=5),
                    ft.Text("✅ Cargar desde base de datos:", size=10, color=colors.GREEN_700, weight=ft.FontWeight.BOLD),
                    ft.Text("   → Solo alumnos que autorizaron uso de datos", size=9),
                    ft.Text("   → Se cargan automáticamente desde el sistema", size=9),
                    ft.Container(height=5),
                    ft.Text("✨ Pega desde Excel: ¡Se convierte automáticamente!", size=10, color=colors.TEAL_400, weight=ft.FontWeight.BOLD),
                    ft.Text("   → Copia columnas EXPEDIENTE y NOMBRE desde Excel", size=9),
                    ft.Text("   → Pega con Ctrl+V (detecta tabs, comas, punto y coma)", size=9),
                    ft.Text("   → ¡Conversión instantánea a formato correcto!", size=9),
                    ft.Container(height=5),
                    ft.Text("📝 Escribe manual: EXPEDIENTE|NOMBRE (uno por línea)", size=10),
                    ft.Text("📂 Carga archivo: Botón de arriba para CSV/Excel", size=10),
                ]),
                padding=10,
                border=ft.border.all(1, colors.TEAL_700),
                border_radius=5,
                bgcolor=colors.with_opacity(0.1, colors.TEAL_700),
            ),
            ft.Container(height=10),
            ft.Text("📁 Configuración de archivo de salida", size=13, weight=ft.FontWeight.BOLD),
            ft.Row([
                nombre_archivo_combo,
                formato_archivo_combo,
            ]),
            ft.Row([
                ruta_guardado_combo,
                btn_seleccionar_carpeta,
            ]),
            ft.Container(height=10),
            ft.ElevatedButton(
                "Extraer datos",
                icon=icons.ROCKET_LAUNCH,
                on_click=btn_extraer_combinado_click,
                style=ft.ButtonStyle(
                    color=colors.WHITE,
                    bgcolor=colors.TEAL_700,
                ),
                height=45,
                width=250,
            ),
        ],
        scroll=ft.ScrollMode.AUTO,
        ),
        padding=15,
    )


def crear_seccion_columnas(
    columnas_extraer, 
    nombre_archivo_extractor,
    formato_archivo_extractor,
    ruta_guardado_extractor,
    picker_guardado_extractor,
    btn_extraer_columnas_click,
    page
):
    """Crea la sección para extraer solo columnas como contenido de sub-tab"""
    
    # Cargar última carpeta guardada
    ultima_carpeta = page.client_storage.get("ultima_carpeta_extractor_columnas")
    if ultima_carpeta:
        ruta_guardado_extractor.value = ultima_carpeta
    
    # Función para manejar la selección de carpeta
    def on_carpeta_seleccionada(e: ft.FilePickerResultEvent):
        if e.path:
            ruta_guardado_extractor.value = e.path + "/"
            # Guardar en client storage para persistir entre sesiones
            page.client_storage.set("ultima_carpeta_extractor_columnas", e.path + "/")
            page.update()
    
    # Crear FilePicker para seleccionar carpeta
    picker = ft.FilePicker(on_result=on_carpeta_seleccionada)
    picker_guardado_extractor["picker"] = picker
    page.overlay.append(picker)
    
    # Botón para abrir el selector de carpeta
    btn_seleccionar_carpeta = ft.IconButton(
        icon=icons.FOLDER_OPEN,
        tooltip="Seleccionar carpeta de destino",
        on_click=lambda _: picker.get_directory_path(dialog_title="Selecciona carpeta de destino"),
    )
    
    return ft.Container(
        content=ft.Column([
            ft.Text("Extrae solo las columnas que especifiques, manteniendo todas las filas", size=12, color=colors.GREY_700),
            ft.Container(height=10),
            columnas_extraer,
            ft.Container(height=10),
            ft.Text("📁 Configuración de archivo de salida", size=13, weight=ft.FontWeight.BOLD),
            ft.Row([
                nombre_archivo_extractor,
                formato_archivo_extractor,
            ]),
            ft.Row([
                ruta_guardado_extractor,
                btn_seleccionar_carpeta,
            ]),
            ft.Container(height=10),
            ft.ElevatedButton(
                "Extraer Columnas",
                icon=icons.VIEW_COLUMN,
                on_click=btn_extraer_columnas_click,
                style=ft.ButtonStyle(
                    color=colors.WHITE,
                    bgcolor=colors.PURPLE_700,
                ),
                height=45,
                width=250,
            ),
        ],
        scroll=ft.ScrollMode.AUTO,
        ),
        padding=15,
    )


def crear_seccion_filas(
    expedientes_buscar, 
    nombres_buscar,
    nombre_archivo_extractor,
    formato_archivo_extractor,
    ruta_guardado_extractor,
    picker_guardado_extractor,
    btn_extraer_filas_click,
    page
):
    """Crea la sección para extraer solo filas como contenido de sub-tab"""
    
    # Cargar última carpeta guardada
    ultima_carpeta = page.client_storage.get("ultima_carpeta_extractor_filas")
    if ultima_carpeta:
        ruta_guardado_extractor.value = ultima_carpeta
    
    # Función para manejar la selección de carpeta (reutiliza el mismo picker)
    def on_carpeta_seleccionada(e: ft.FilePickerResultEvent):
        if e.path:
            ruta_guardado_extractor.value = e.path + "/"
            # Guardar en client storage para persistir entre sesiones
            page.client_storage.set("ultima_carpeta_extractor_filas", e.path + "/")
            page.update()
    
    # Si el picker no existe, crearlo
    if picker_guardado_extractor["picker"] is None:
        picker = ft.FilePicker(on_result=on_carpeta_seleccionada)
        picker_guardado_extractor["picker"] = picker
        page.overlay.append(picker)
    
    # Botón para abrir el selector de carpeta
    btn_seleccionar_carpeta = ft.IconButton(
        icon=icons.FOLDER_OPEN,
        tooltip="Seleccionar carpeta de destino",
        on_click=lambda _: picker_guardado_extractor["picker"].get_directory_path(dialog_title="Selecciona carpeta de destino"),
    )
    
    return ft.Container(
        content=ft.Column([
            ft.Text("Filtra solo las filas por EXPEDIENTE y/o NOMBRE, manteniendo todas las columnas", size=12, color=colors.GREY_700),
            ft.Container(height=10),
            expedientes_buscar,
            nombres_buscar,
            ft.Container(height=10),
            ft.Text("📁 Configuración de archivo de salida", size=13, weight=ft.FontWeight.BOLD),
            ft.Row([
                nombre_archivo_extractor,
                formato_archivo_extractor,
            ]),
            ft.Row([
                ruta_guardado_extractor,
                btn_seleccionar_carpeta,
            ]),
            ft.Container(height=10),
            ft.ElevatedButton(
                "Extraer Filas",
                icon=icons.FILTER_LIST,
                on_click=btn_extraer_filas_click,
                style=ft.ButtonStyle(
                    color=colors.WHITE,
                    bgcolor=colors.ORANGE_700,
                ),
                height=45,
                width=250,
            ),
        ],
        scroll=ft.ScrollMode.AUTO,
        ),
        padding=15,
    )


def crear_seccion_ordenar(
    nombre_archivo_extractor,
    formato_archivo_extractor,
    ruta_guardado_extractor,
    picker_guardado_extractor,
    btn_ordenar_click,
    page
):
    """Crea la sección para ordenar columnas como contenido de sub-tab"""
    
    # Cargar última carpeta guardada
    ultima_carpeta = page.client_storage.get("ultima_carpeta_extractor_ordenar")
    if ultima_carpeta:
        ruta_guardado_extractor.value = ultima_carpeta
    
    # Función para manejar la selección de carpeta (reutiliza el mismo picker)
    def on_carpeta_seleccionada(e: ft.FilePickerResultEvent):
        if e.path:
            ruta_guardado_extractor.value = e.path + "/"
            # Guardar en client storage para persistir entre sesiones
            page.client_storage.set("ultima_carpeta_extractor_ordenar", e.path + "/")
            page.update()
    
    # Si el picker no existe, crearlo
    if picker_guardado_extractor["picker"] is None:
        picker = ft.FilePicker(on_result=on_carpeta_seleccionada)
        picker_guardado_extractor["picker"] = picker
        page.overlay.append(picker)
    
    # Botón para abrir el selector de carpeta
    btn_seleccionar_carpeta = ft.IconButton(
        icon=icons.FOLDER_OPEN,
        tooltip="Seleccionar carpeta de destino",
        on_click=lambda _: picker_guardado_extractor["picker"].get_directory_path(dialog_title="Selecciona carpeta de destino"),
    )
    
    return ft.Container(
        content=ft.Column([
            ft.Text("Reorganiza las columnas del archivo según el estándar LCC HUB (26 columnas)", size=12, color=colors.GREY_700),
            ft.Container(height=10),
            ft.Container(
                content=ft.Column([
                    ft.Text("📋 Columnas estándar:", size=11, weight=ft.FontWeight.BOLD),
                    ft.Text("• El archivo se reorganiza según el orden predefinido", size=10),
                    ft.Text("• Las columnas faltantes se añaden vacías", size=10),
                    ft.Text("• Las columnas extra se mantienen al final", size=10),
                ]),
                padding=8,
                border=ft.border.all(1, colors.INDIGO_700),
                border_radius=5,
                bgcolor=colors.with_opacity(0.1, colors.INDIGO_700),
            ),
            ft.Container(height=10),
            ft.Text("📁 Configuración de archivo de salida", size=13, weight=ft.FontWeight.BOLD),
            ft.Row([
                nombre_archivo_extractor,
                formato_archivo_extractor,
            ]),
            ft.Row([
                ruta_guardado_extractor,
                btn_seleccionar_carpeta,
            ]),
            ft.Container(height=10),
            ft.ElevatedButton(
                "Ordenar Columnas",
                icon=icons.SORT,
                on_click=btn_ordenar_click,
                style=ft.ButtonStyle(
                    color=colors.WHITE,
                    bgcolor=colors.BLUE_700,
                ),
                height=45,
                width=250,
            ),
        ],
        scroll=ft.ScrollMode.AUTO,
        ),
        padding=15,
    )


def crear_seccion_limpiar(
    nombre_archivo_extractor,
    formato_archivo_extractor,
    ruta_guardado_extractor,
    picker_guardado_extractor,
    btn_limpiar_click,
    page
):
    """Crea la sección para limpiar datos de materias como contenido de sub-tab"""
    
    # Función para manejar la selección de carpeta (reutiliza el mismo picker)
    def on_carpeta_seleccionada(e: ft.FilePickerResultEvent):
        if e.path:
            ruta_guardado_extractor.value = e.path + "/"
            page.update()
    
    # Si el picker no existe, crearlo
    if picker_guardado_extractor["picker"] is None:
        picker = ft.FilePicker(on_result=on_carpeta_seleccionada)
        picker_guardado_extractor["picker"] = picker
        page.overlay.append(picker)
    
    # Botón para abrir el selector de carpeta
    btn_seleccionar_carpeta = ft.IconButton(
        icon=icons.FOLDER_OPEN,
        tooltip="Seleccionar carpeta de destino",
        on_click=lambda _: picker_guardado_extractor["picker"].get_directory_path(dialog_title="Selecciona carpeta de destino"),
    )
    
    return ft.Container(
        content=ft.Column([
            ft.Text("Limpia comas de columnas de materias y textos de columna de inglés", size=12, color=colors.BLUE_700),
            ft.Container(height=10),
            ft.Container(
                content=ft.Column([
                    ft.Text("🧹 ¿Qué hace esta operación?", size=11, weight=ft.FontWeight.BOLD),
                    ft.Text("1. Elimina comas de las siguientes columnas:", size=10, weight=ft.FontWeight.BOLD),
                    ft.Container(height=3),
                    ft.Text("  • MATERIAS INSCRITAS", size=10, color=colors.BLUE_400),
                    ft.Text("  • MATERIAS ACREDITADAS", size=10, color=colors.BLUE_400),
                    ft.Text("  • MATERIAS REPROBADAS", size=10, color=colors.BLUE_400),
                    ft.Text("  • MATERIAS SEGUNDA INSCR", size=10, color=colors.BLUE_400),
                    ft.Text("  • MATERIAS TERCERA INSCR", size=10, color=colors.BLUE_400),
                    ft.Text("  • MATERIAS BAJAS VOLUNTARIAS", size=10, color=colors.BLUE_400),
                    ft.Container(height=5),
                    ft.Text("2. Elimina textos de la columna NIVEL/CICLO INGLES:", size=10, weight=ft.FontWeight.BOLD),
                    ft.Container(height=3),
                    ft.Text("  • Elimina: 'de 4 ACREDITADO'", size=10, color=colors.ORANGE_400),
                    ft.Text("  • Elimina: 'de 4 PENDIENTE'", size=10, color=colors.ORANGE_400),
                    ft.Text("  • Elimina: 'de 4 REQUISITO ACREDITADO PARA TITULACIÓN'", size=10, color=colors.ORANGE_400),
                    ft.Container(height=3),
                    ft.Text("3. Reemplaza valores por cero (0):", size=10, weight=ft.FontWeight.BOLD),
                    ft.Container(height=3),
                    ft.Text("  • 'NP' → '0'", size=10, color=colors.RED_400),
                    ft.Text("  • 'INTRO' → '0'", size=10, color=colors.RED_400),
                    ft.Container(height=5),
                    ft.Text("✨ Comas → espacios | Textos específicos → eliminados | NP/INTRO → 0", size=10, weight=ft.FontWeight.BOLD, color=colors.GREEN_400),
                    ft.Text("Ejemplo: 'MAT101,MAT102' → 'MAT101 MAT102'", size=9, italic=True),
                    ft.Text("Ejemplo: '3 de 4 ACREDITADO' → '3'", size=9, italic=True),
                    ft.Text("Ejemplo: 'NP' → '0' | 'INTRO' → '0'", size=9, italic=True),
                ]),
                padding=10,
                border=ft.border.all(1, colors.DEEP_PURPLE_700),
                border_radius=5,
                bgcolor=colors.with_opacity(0.1, colors.DEEP_PURPLE_700),
            ),
            ft.Container(height=10),
            ft.Text("📁 Configuración de archivo de salida", size=13, weight=ft.FontWeight.BOLD),
            ft.Row([
                nombre_archivo_extractor,
                formato_archivo_extractor,
            ]),
            ft.Row([
                ruta_guardado_extractor,
                btn_seleccionar_carpeta,
            ]),
            ft.Container(height=10),
            ft.ElevatedButton(
                "Limpiar Datos",
                icon=icons.CLEANING_SERVICES,
                on_click=btn_limpiar_click,
                style=ft.ButtonStyle(
                    color=colors.WHITE,
                    bgcolor=colors.DEEP_PURPLE_700,
                ),
                height=45,
                width=250,
            ),
        ],
        scroll=ft.ScrollMode.AUTO,
        ),
        padding=15,
    )
