"""
Handlers para cargar datos desde diferentes fuentes
"""
import flet as ft


def crear_handler_cargar_desde_bd(page, criterios_busqueda_combo):
    """
    Crea el handler para cargar alumnos autorizados desde la base de datos
    
    Args:
        page: Página de Flet
        criterios_busqueda_combo: TextField donde se cargan los criterios
    
    Returns:
        Función handler
    """
    def cargar_desde_base_datos(e):
        try:
            from utils.database import DatabaseManager
            from utils.notificaciones import mostrar_notificacion_con_detalles
            
            db_manager = DatabaseManager()
            
            # Obtener solo alumnos autorizados
            alumnos_autorizados = db_manager.obtener_alumnos_autorizados()
            
            if not alumnos_autorizados:
                from utils.notificaciones import mostrar_notificacion
                mostrar_notificacion(
                    page,
                    mensaje="No hay alumnos autorizados en la base de datos",
                    tipo="warning",
                    duracion=4000
                )
                return
            
            # Construir texto con formato EXPEDIENTE|NOMBRE
            criterios = []
            for expediente, nombre in alumnos_autorizados:
                if expediente and nombre:
                    criterios.append(f"{expediente}|{nombre}")
            
            criterios_busqueda_combo.value = "\n".join(criterios)
            
            # Notificación con detalles
            mostrar_notificacion_con_detalles(
                page,
                titulo="✅ Alumnos autorizados cargados",
                detalles=[
                    f"Total de alumnos autorizados: {len(criterios)}",
                    "Estos alumnos autorizaron el uso de sus datos personales"
                ],
                tipo="success"
            )
            
            page.update()
            
        except Exception as error:
            from utils.notificaciones import mostrar_notificacion_con_detalles
            mostrar_notificacion_con_detalles(
                page,
                titulo="Error al cargar desde base de datos",
                detalles=str(error),
                tipo="error",
                duracion=5000
            )
    
    return cargar_desde_base_datos


def crear_handler_cargar_desde_archivo(page, criterios_busqueda_combo):
    """
    Crea el handler para cargar criterios desde un archivo CSV/Excel
    
    Args:
        page: Página de Flet
        criterios_busqueda_combo: TextField donde se cargan los criterios
    
    Returns:
        Función handler
    """
    def cargar_criterios_desde_archivo(e: ft.FilePickerResultEvent):
        if e.files and len(e.files) > 0:
            archivo = e.files[0].path
            try:
                import pandas as pd
                from utils.file_reader import leer_archivo_universal
                from utils.notificaciones import mostrar_notificacion_con_detalles
                
                # Leer el archivo
                df = leer_archivo_universal(archivo)
                
                # Buscar columnas EXPEDIENTE y NOMBRE (case-insensitive)
                expediente_col = None
                nombre_col = None
                
                for col in df.columns:
                    col_upper = col.strip().upper()
                    if 'EXPEDIENTE' in col_upper:
                        expediente_col = col
                    elif 'NOMBRE' in col_upper:
                        nombre_col = col
                
                if expediente_col and nombre_col:
                    # Construir texto con formato EXPEDIENTE|NOMBRE
                    criterios = []
                    for _, row in df.iterrows():
                        exp = str(row[expediente_col]).strip()
                        nom = str(row[nombre_col]).strip()
                        if exp and nom and exp != 'nan' and nom != 'nan':
                            criterios.append(f"{exp}|{nom}")
                    
                    criterios_busqueda_combo.value = "\n".join(criterios)
                    
                    # Notificación mejorada con detalles
                    import os
                    mostrar_notificacion_con_detalles(
                        page,
                        titulo="Criterios cargados exitosamente",
                        detalles=[
                            f"Archivo: {os.path.basename(archivo)}",
                            f"Total de criterios: {len(criterios)}"
                        ],
                        tipo="success"
                    )
                else:
                    from utils.notificaciones import mostrar_notificacion
                    mostrar_notificacion(
                        page,
                        mensaje="El archivo debe tener columnas 'EXPEDIENTE' y 'NOMBRE'",
                        tipo="warning",
                        duracion=4000
                    )
                
                page.update()
                
            except Exception as error:
                from utils.notificaciones import mostrar_notificacion_con_detalles
                mostrar_notificacion_con_detalles(
                    page,
                    titulo="Error al cargar archivo",
                    detalles=str(error),
                    tipo="error",
                    duracion=5000
                )
    
    return cargar_criterios_desde_archivo
