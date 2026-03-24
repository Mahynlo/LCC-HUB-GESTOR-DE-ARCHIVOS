"""
Tab de Cargar Datos Oficiales
Permite cargar archivos CSV/Excel con datos de alumnos mediante drag & drop
"""
import flet as ft
from flet_core import colors, icons
import pandas as pd
from pathlib import Path
from utils.database import DatabaseManager
from utils.notificaciones import mostrar_notificacion


def crear_tab_cargar_oficiales(page, db_manager: DatabaseManager):
    """
    Crea el tab de carga de datos oficiales
    
    Args:
        page: Página de Flet
        db_manager: Instancia de DatabaseManager
    
    Returns:
        Container con el contenido del tab
    """
    
    # Estado de carga
    archivo_cargado = {"path": None, "nombre": None}
    
    # Área de texto para resultados
    texto_resultado = ft.Text("", size=14)
    
    # Área de logs
    log_area = ft.TextField(
        multiline=True,
        read_only=True,
        min_lines=8,
        max_lines=15,
        border_radius=10,
        visible=False,
    )
    
    def agregar_log(mensaje: str):
        """Agrega un mensaje al log"""
        log_area.value = (log_area.value or "") + mensaje + "\n"
        log_area.visible = True
        page.update()
    
    def limpiar_logs():
        """Limpia el área de logs"""
        log_area.value = ""
        log_area.visible = False
        page.update()
    
    def procesar_archivo(file_path: str):
        """
        Procesa el archivo CSV/Excel cargado
        
        Args:
            file_path: Ruta al archivo
        """
        try:
            limpiar_logs()
            agregar_log(f"📂 Procesando archivo: {Path(file_path).name}")
            
            # Leer archivo según extensión
            extension = Path(file_path).suffix.lower()
            
            if extension == '.csv':
                df = pd.read_csv(file_path, encoding='utf-8-sig')
                agregar_log("✅ Archivo CSV leído correctamente")
            elif extension in ['.xlsx', '.xls']:
                df = pd.read_excel(file_path)
                agregar_log("✅ Archivo Excel leído correctamente")
            else:
                raise ValueError("Formato de archivo no soportado. Use CSV o Excel (.xlsx, .xls)")
            
            agregar_log(f"📊 Total de filas en el archivo: {len(df)}")
            
            # Detectar columnas de expediente y nombre
            columnas = df.columns.str.lower().str.strip()
            
            # Buscar columna de expediente
            col_expediente = None
            for col_nombre in ['expediente', 'no. expediente', 'numero expediente', 'exp', 'id']:
                if col_nombre in columnas:
                    col_expediente = df.columns[columnas.get_loc(col_nombre)]
                    break
            
            # Buscar columna de nombre
            col_nombre = None
            for col_nom in ['nombre', 'nombre completo', 'alumno', 'estudiante']:
                if col_nom in columnas:
                    col_nombre = df.columns[columnas.get_loc(col_nom)]
                    break
            
            # Buscar columna de autorizado (opcional, para archivos de backup)
            col_autorizado = None
            for col_aut in ['autorizado', 'autorización', 'autorizacion', 'firma', 'firmado']:
                if col_aut in columnas:
                    col_autorizado = df.columns[columnas.get_loc(col_aut)]
                    break
            
            if not col_expediente:
                raise ValueError(
                    "No se encontró la columna de expediente. "
                    "Asegúrate de que haya una columna llamada 'Expediente', 'No. Expediente' o similar"
                )
            
            if not col_nombre:
                raise ValueError(
                    "No se encontró la columna de nombre. "
                    "Asegúrate de que haya una columna llamada 'Nombre', 'Nombre Completo' o similar"
                )
            
            agregar_log(f"📋 Columna de expediente detectada: '{col_expediente}'")
            agregar_log(f"📋 Columna de nombre detectada: '{col_nombre}'")
            
            # Detectar si es un archivo de backup (tiene columna de autorizado)
            es_backup = col_autorizado is not None
            if es_backup:
                agregar_log(f"🔄 Archivo de backup detectado - Columna autorizado: '{col_autorizado}'")
                agregar_log("💾 Se restaurarán los estados de autorización")
            
            # Extraer datos y limpiar
            alumnos_data = []
            autorizaciones_data = []
            filas_validas = 0
            filas_invalidas = 0
            
            for idx, row in df.iterrows():
                expediente = str(row[col_expediente]).strip()
                nombre = str(row[col_nombre]).strip()
                
                # Validar datos
                if expediente and nombre and expediente.lower() != 'nan' and nombre.lower() != 'nan':
                    alumnos_data.append((expediente, nombre))
                    
                    # Si es un archivo de backup, extraer el estado de autorización
                    if es_backup:
                        autorizado_str = str(row[col_autorizado]).strip().lower()
                        autorizado = autorizado_str in ['si', 'sí', 'yes', 'true', '1', 'autorizado']
                        autorizaciones_data.append((expediente, autorizado))
                    
                    filas_validas += 1
                else:
                    filas_invalidas += 1
            
            agregar_log(f"✅ Filas válidas: {filas_validas}")
            if filas_invalidas > 0:
                agregar_log(f"⚠️ Filas omitidas (datos incompletos): {filas_invalidas}")
            
            if not alumnos_data:
                raise ValueError("No se encontraron datos válidos en el archivo")
            
            # Cargar a la base de datos
            agregar_log("💾 Cargando datos a la base de datos...")
            nuevos, actualizados = db_manager.cargar_alumnos_desde_lista(alumnos_data)
            
            agregar_log(f"✅ Alumnos nuevos agregados: {nuevos}")
            agregar_log(f"🔄 Alumnos actualizados: {actualizados}")
            
            # Si es un backup, restaurar los estados de autorización
            autorizaciones_restauradas = 0
            autorizados_count = 0
            no_autorizados_count = 0
            
            if es_backup and autorizaciones_data:
                agregar_log("🔄 Restaurando estados de autorización...")
                for expediente, autorizado in autorizaciones_data:
                    if db_manager.establecer_autorizacion(expediente, autorizado):
                        autorizaciones_restauradas += 1
                        if autorizado:
                            autorizados_count += 1
                        else:
                            no_autorizados_count += 1
                
                agregar_log(f"✅ Autorizaciones restauradas: {autorizaciones_restauradas}")
                agregar_log(f"   ✓ Autorizados: {autorizados_count}")
                agregar_log(f"   ✗ No autorizados: {no_autorizados_count}")
            
            agregar_log("✅ ¡Proceso completado exitosamente!")
            
            # Mostrar resumen
            if es_backup:
                texto_resultado.value = (
                    f"✅ Backup restaurado exitosamente\n"
                    f"📊 Total procesado: {len(alumnos_data)} alumnos\n"
                    f"➕ Nuevos: {nuevos} | 🔄 Actualizados: {actualizados}\n"
                    f"🔐 Autorizaciones restauradas: {autorizaciones_restauradas}\n"
                    f"   ✓ Autorizados: {autorizados_count} | ✗ No autorizados: {no_autorizados_count}"
                )
            else:
                texto_resultado.value = (
                    f"✅ Archivo cargado exitosamente\n"
                    f"📊 Total procesado: {len(alumnos_data)} alumnos\n"
                    f"➕ Nuevos: {nuevos} | 🔄 Actualizados: {actualizados}"
                )
            texto_resultado.color = colors.GREEN_700
            
            # Mostrar notificación
            if es_backup:
                mostrar_notificacion(
                    page,
                    f"Backup restaurado: {len(alumnos_data)} alumnos, {autorizaciones_restauradas} autorizaciones",
                    tipo="success",
                    duracion=4000
                )
            else:
                mostrar_notificacion(
                    page,
                    f"{len(alumnos_data)} alumnos cargados exitosamente (Nuevos: {nuevos}, Actualizados: {actualizados})",
                    tipo="success",
                    duracion=4000
                )
            
        except Exception as e:
            agregar_log(f"❌ Error: {str(e)}")
            texto_resultado.value = f"❌ Error al procesar el archivo:\n{str(e)}"
            texto_resultado.color = colors.RED_700
            
            mostrar_notificacion(
                page,
                f"Error al procesar el archivo: {str(e)}",
                tipo="error"
            )
        
        page.update()
    
    def on_file_picker_result(e: ft.FilePickerResultEvent):
        """Handler para cuando se selecciona un archivo"""
        if e.files:
            file_path = e.files[0].path
            archivo_cargado["path"] = file_path
            archivo_cargado["nombre"] = e.files[0].name
            
            # Actualizar indicador visual
            texto_archivo.value = f"📄 {archivo_cargado['nombre']}"
            texto_archivo.color = colors.BLUE_700
            
            # Procesar archivo automáticamente
            procesar_archivo(file_path)
    
    # File picker
    file_picker = ft.FilePicker(on_result=on_file_picker_result)
    page.overlay.append(file_picker)
    
    # Texto del archivo seleccionado
    texto_archivo = ft.Text(
        "Arrastra un archivo CSV o Excel o presiona para buscar uno",
        size=12,
        color=colors.GREY_600,
        text_align=ft.TextAlign.CENTER,
    )
    
    def on_drop_file(e: ft.DragTargetEvent):
        """Handler para drag & drop de archivos"""
        if e.data:
            # En Flet, el drag & drop de archivos externos aún está limitado
            # Por ahora, usamos el file picker
            file_picker.pick_files(
                allowed_extensions=["csv", "xlsx", "xls"],
                dialog_title="Seleccionar archivo de alumnos",
            )
    
    def on_click_area(e):
        """Handler para click en el área de carga"""
        file_picker.pick_files(
            allowed_extensions=["csv", "xlsx", "xls"],
            dialog_title="Seleccionar archivo de alumnos",
        )
    
    # Área de drag & drop / click
    area_carga = ft.Container(
        content=ft.Column([
            ft.Icon(icons.CLOUD_UPLOAD, size=80, color=colors.BLUE_400),
            ft.Text(
                "Arrastra un archivo aquí",
                size=18,
                weight=ft.FontWeight.BOLD,
                color=colors.BLUE_700,
            ),
            ft.Text(
                "o haz click para seleccionar",
                size=14,
                color=colors.GREY_600,
            ),
            ft.Container(height=10),
            texto_archivo,
            ft.Container(height=10),
            ft.Text(
                "Formatos soportados: CSV, Excel (.xlsx, .xls)",
                size=11,
                color=colors.GREY_500,
                italic=True,
            ),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=5),
        alignment=ft.alignment.center,
        bgcolor=colors.with_opacity(0.05, colors.BLUE_700),
        border=ft.border.all(2, colors.BLUE_300),
        border_radius=15,
        padding=40,
        height=300,
        on_click=on_click_area,
        ink=True,
    )
    
    # Información sobre el formato requerido
    info_formato = ft.Container(
        content=ft.Column([
            ft.Row([
                ft.Icon(icons.INFO_OUTLINE, size=20, color=colors.BLUE_700),
                ft.Text("Formato Requerido", size=14, weight=ft.FontWeight.BOLD, color=colors.BLUE_700),
            ], spacing=5),
            ft.Container(height=5),
            ft.Text(
                "El archivo debe contener al menos estas columnas:",
                size=12,
                color=colors.GREY_700,
            ),
            ft.Container(height=5),
            ft.Row([
                ft.Icon(icons.ARROW_RIGHT, size=16, color=colors.GREY_600),
                ft.Text("Expediente", size=12, weight=ft.FontWeight.BOLD),
                ft.Text("(o 'No. Expediente', 'Exp', 'ID')", size=11, color=colors.GREY_600),
            ], spacing=5),
            ft.Row([
                ft.Icon(icons.ARROW_RIGHT, size=16, color=colors.GREY_600),
                ft.Text("Nombre", size=12, weight=ft.FontWeight.BOLD),
                ft.Text("(o 'Nombre Completo', 'Alumno', 'Estudiante')", size=11, color=colors.GREY_600),
            ], spacing=5),
            ft.Container(height=8),
            ft.Row([
                ft.Icon(icons.BACKUP, size=16, color=colors.GREEN_700),
                ft.Text("Para restaurar backup:", size=12, weight=ft.FontWeight.BOLD, color=colors.GREEN_700),
            ], spacing=5),
            ft.Row([
                ft.Icon(icons.ARROW_RIGHT, size=16, color=colors.GREY_600),
                ft.Text("Autorizado", size=12, weight=ft.FontWeight.BOLD),
                ft.Text("(Sí/No)", size=11, color=colors.GREY_600),
            ], spacing=5),
            ft.Container(height=5),
            ft.Text(
                "💡 Puede cargar archivos exportados desde el Buscador para restaurar autorizaciones",
                size=11,
                color=colors.GREEN_700,
                italic=True,
            ),
        ]),
        bgcolor=colors.with_opacity(0.05, colors.BLUE_700),
        border=ft.border.all(1, colors.BLUE_300),
        border_radius=10,
        padding=15,
    )
    
    # Layout del tab
    contenido = ft.Column([
        ft.Text("📂 Cargar Datos Oficiales", size=20, weight=ft.FontWeight.BOLD),
        ft.Container(height=5),
        ft.Text(
            "Carga archivos oficiales con datos de alumnos o restaura un backup con autorizaciones.",
            size=13,
            color=colors.GREY_700,
        ),
        ft.Container(height=15),
        
        # Información del formato
        info_formato,
        
        ft.Container(height=15),
        
        # Área de carga
        area_carga,
        
        ft.Container(height=15),
        
        # Resultado
        texto_resultado,
        
        ft.Container(height=10),
        
        # Logs
        log_area,
    ], scroll=ft.ScrollMode.AUTO, expand=True)
    
    return ft.Container(
        content=contenido,
        padding=20,
        expand=True,
    )
