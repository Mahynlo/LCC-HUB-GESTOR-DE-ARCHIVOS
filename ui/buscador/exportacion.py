"""
Módulo de Exportación y Backup
Maneja la exportación de datos y creación de backups
"""
import pandas as pd
from pathlib import Path
from datetime import datetime
from flet_core import colors
from utils.notificaciones import mostrar_notificacion, mostrar_notificacion_con_detalles


def exportar_con_backup(db_manager, tipo_filtro="todos"):
    """Exporta lista de alumnos y crea backup automático
    
    Args:
        db_manager: Instancia de DatabaseManager
        tipo_filtro: 'autorizados', 'no_autorizados' o 'todos'
    
    Returns:
        Tupla (DataFrame, lista_alumnos) o None si no hay datos
    """
    # Obtener alumnos según filtro
    if tipo_filtro == "autorizados":
        alumnos = db_manager.obtener_alumnos_autorizados()
        if alumnos:
            df = pd.DataFrame(alumnos, columns=["Expediente", "Nombre"])
            df["Autorizado"] = "Sí"
    elif tipo_filtro == "no_autorizados":
        # Obtener todos y filtrar no autorizados
        conn = db_manager._get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT a.expediente, a.nombre
            FROM alumnos a
            INNER JOIN autorizaciones au ON a.expediente = au.expediente
            WHERE au.autorizado = 0
            ORDER BY a.nombre
        """)
        alumnos = cursor.fetchall()
        conn.close()
        if alumnos:
            df = pd.DataFrame(alumnos, columns=["Expediente", "Nombre"])
            df["Autorizado"] = "No"
    else:  # todos
        # Obtener todos los alumnos con su estado
        conn = db_manager._get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT a.expediente, a.nombre, COALESCE(au.autorizado, 0) AS autorizado
            FROM alumnos a
            LEFT JOIN autorizaciones au ON a.expediente = au.expediente
            ORDER BY a.nombre
        """)
        alumnos = cursor.fetchall()
        conn.close()
        if alumnos:
            df = pd.DataFrame(alumnos, columns=["Expediente", "Nombre", "Autorizado"])
            df["Autorizado"] = df["Autorizado"].apply(lambda x: "Sí" if x else "No")
    
    if not alumnos:
        return None
    
    return df, alumnos


def limpiar_backups_antiguos(backup_dir: Path, tipo_filtro: str, max_backups: int = 90):
    """Elimina backups antiguos manteniendo solo los más recientes (uno por día)
    
    Args:
        backup_dir: Directorio de backups
        tipo_filtro: Tipo de backup (todos, autorizados, no_autorizados)
        max_backups: Número máximo de días de backups a mantener (default: 90 días = 3 meses)
    """
    try:
        # Buscar todos los backups del mismo tipo
        patron = f"backup_{tipo_filtro}_*.xlsx"
        backups = list(backup_dir.glob(patron))
        
        # Ordenar por nombre (fecha en formato YYYYMMDD, más reciente primero)
        backups.sort(reverse=True)
        
        # Eliminar los backups más antiguos (mantener solo los últimos N días)
        if len(backups) > max_backups:
            backups_a_eliminar = backups[max_backups:]
            for backup in backups_a_eliminar:
                backup.unlink()  # Eliminar archivo
    except Exception:
        # Ignorar errores de limpieza para no interrumpir el flujo
        pass


def crear_backup_automatico(page, db_manager, tipo_filtro="todos", silencioso=False, btn_backup_automatico=None):
    """Crea backup automático en carpeta storage/backup
    
    Args:
        page: Página de Flet
        db_manager: Instancia de DatabaseManager
        tipo_filtro: Tipo de alumnos a exportar
        silencioso: Si es True, anima el botón en lugar de notificación
        btn_backup_automatico: Referencia al botón de backup para animación
    """
    try:
        resultado = exportar_con_backup(db_manager, tipo_filtro)
        if not resultado:
            mostrar_notificacion(
                page,
                f"No hay alumnos {tipo_filtro.replace('_', ' ')} para exportar",
                tipo="warning"
            )
            page.update()
            return
        
        df, alumnos = resultado
        
        # Crear carpeta de backup
        backup_dir = Path("storage/backup")
        backup_dir.mkdir(parents=True, exist_ok=True)
        
        # Nombre de archivo con fecha del día (sobrescribe el del mismo día)
        fecha = datetime.now().strftime("%Y%m%d")
        nombre_archivo = f"backup_{tipo_filtro}_{fecha}.xlsx"
        ruta_backup = backup_dir / nombre_archivo
        
        # Guardar backup (sobrescribe si ya existe uno del mismo día)
        df.to_excel(ruta_backup, index=False)
        
        # Limpiar backups antiguos (mantener solo los últimos 3 meses = 90 días)
        limpiar_backups_antiguos(backup_dir, tipo_filtro, max_backups=90)
        
        # Si es silencioso, animar el botón
        if silencioso and btn_backup_automatico:
            # Cambiar color del botón temporalmente para indicar backup
            btn_backup_automatico.icon_color = colors.GREEN_700
            btn_backup_automatico.tooltip = f"✅ Backup guardado: {nombre_archivo}"
            page.update()
            
            # Restaurar después de 2 segundos
            import threading
            import time
            
            def restaurar_boton():
                time.sleep(2)
                btn_backup_automatico.icon_color = colors.PURPLE_700
                btn_backup_automatico.tooltip = "Crear backup automático en storage/backup"
                page.update()
            
            threading.Thread(target=restaurar_boton, daemon=True).start()
        else:
            # Mostrar notificación completa
            mostrar_notificacion_con_detalles(
                page,
                "Backup creado exitosamente",
                [f"{len(alumnos)} alumnos guardados", f"Archivo: {nombre_archivo}"],
                tipo="success"
            )
            page.update()
    except Exception as ex:
        # Siempre mostrar errores
        mostrar_notificacion(
            page,
            f"Error al crear backup: {str(ex)}",
            tipo="error"
        )
        page.update()


def crear_handler_exportar(page, db_manager, tipo_filtro):
    """Crea un handler para exportar lista de alumnos según filtro
    
    Args:
        page: Página de Flet
        db_manager: Instancia de DatabaseManager
        tipo_filtro: 'autorizados', 'no_autorizados' o 'todos'
    
    Returns:
        Función handler para el evento on_click
    """
    import flet as ft
    
    def _exportar(e):
        resultado = exportar_con_backup(db_manager, tipo_filtro)
        if not resultado:
            mostrar_notificacion(
                page,
                f"No hay alumnos {tipo_filtro.replace('_', ' ')} para exportar",
                tipo="warning"
            )
            page.update()
            return
        
        df, alumnos = resultado
        
        # Recuperar última carpeta guardada del client storage
        clave_storage = f"ultima_carpeta_exportacion_{tipo_filtro}"
        ultima_carpeta = page.client_storage.get(clave_storage)
        
        # File picker para guardar
        def guardar_exportacion(e: ft.FilePickerResultEvent):
            if e.path:
                try:
                    ruta = e.path
                    # Guardar según extensión
                    if ruta.lower().endswith('.csv'):
                        df.to_csv(ruta, index=False, encoding='utf-8-sig')
                    else:
                        # Asegurar extensión .xlsx
                        if not ruta.lower().endswith('.xlsx'):
                            ruta += '.xlsx'
                        df.to_excel(ruta, index=False)
                    
                    # Guardar la carpeta en client storage para persistir entre sesiones
                    carpeta_seleccionada = str(Path(ruta).parent)
                    page.client_storage.set(clave_storage, carpeta_seleccionada)
                    
                    # Notificación mejorada con detalles
                    mostrar_notificacion_con_detalles(
                        page,
                        "Lista exportada exitosamente",
                        [f"{len(alumnos)} alumnos exportados", f"Guardado en: {ruta}"],
                        tipo="success"
                    )
                    page.update()
                except Exception as ex:
                    # Notificación de error
                    mostrar_notificacion(
                        page,
                        f"Error al exportar: {str(ex)}",
                        tipo="error"
                    )
                    page.update()
        
        # Crear FilePicker y agregarlo a overlay
        picker_exportar = ft.FilePicker(on_result=guardar_exportacion)
        page.overlay.append(picker_exportar)
        page.update()
        
        # Nombre de archivo según tipo
        nombres_archivo = {
            "autorizados": "alumnos_autorizados.xlsx",
            "no_autorizados": "alumnos_no_autorizados.xlsx",
            "todos": "alumnos_completo.xlsx"
        }
        
        # Abrir diálogo de guardado con carpeta inicial si existe
        picker_exportar.save_file(
            dialog_title=f"Exportar lista de alumnos {tipo_filtro.replace('_', ' ')}",
            file_name=nombres_archivo[tipo_filtro],
            allowed_extensions=["xlsx", "csv"],
            initial_directory=ultima_carpeta,
        )
    
    return _exportar
