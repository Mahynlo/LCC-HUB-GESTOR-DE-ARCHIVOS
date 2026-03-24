"""
Utilidades para el almacenamiento local de datos
"""

def obtener_historial_archivos(page):
    """Obtiene el historial de archivos del almacenamiento local"""
    return page.client_storage.get("historial_archivos") or []

def obtener_ultimo_archivo_salida(page):
    """Obtiene el último nombre de archivo de salida"""
    return page.client_storage.get("ultimo_archivo_salida") or ""

def guardar_en_historial(page, ruta, historial_archivos, actualizar_callback):
    """
    Guarda un archivo en el historial
    
    Args:
        page: Página de Flet
        ruta: Ruta del archivo a guardar
        historial_archivos: Lista actual del historial
        actualizar_callback: Función para actualizar el dropdown
    """
    if ruta and ruta not in historial_archivos:
        historial_archivos.insert(0, ruta)
        # Mantener solo los últimos 10 archivos
        if len(historial_archivos) > 10:
            historial_archivos.pop()
        page.client_storage.set("historial_archivos", historial_archivos)
        actualizar_callback()

def guardar_archivo_salida(page, nombre):
    """Guarda el último nombre de archivo de salida"""
    page.client_storage.set("ultimo_archivo_salida", nombre)

def obtener_columnas_guardadas(page):
    """Obtiene las columnas guardadas para extracción combinada"""
    return page.client_storage.get("columnas_extraer_combo") or ""

def guardar_columnas_extraer(page, columnas):
    """Guarda las columnas para extracción combinada"""
    page.client_storage.set("columnas_extraer_combo", columnas)

def obtener_criterios_guardados(page):
    """Obtiene los criterios de búsqueda guardados para extracción combinada"""
    return page.client_storage.get("criterios_busqueda_combo") or ""

def guardar_criterios_busqueda(page, criterios):
    """Guarda los criterios de búsqueda para extracción combinada"""
    page.client_storage.set("criterios_busqueda_combo", criterios)

def obtener_estructura_base(page):
    """Obtiene la estructura base guardada para comparación"""
    return page.client_storage.get("estructura_base_comparacion")

def guardar_estructura_base(page, estructura):
    """
    Guarda la estructura de un archivo base para comparaciones futuras
    
    Args:
        page: Página de Flet
        estructura: Diccionario con:
            - nombre_archivo: nombre del archivo base
            - columnas: lista de nombres de columnas
            - formatos: diccionario {columna: set(formatos)}
            - fecha: timestamp de cuando se guardó
    """
    page.client_storage.set("estructura_base_comparacion", estructura)

def limpiar_estructura_base(page):
    """Elimina la estructura base guardada"""
    page.client_storage.remove("estructura_base_comparacion")
