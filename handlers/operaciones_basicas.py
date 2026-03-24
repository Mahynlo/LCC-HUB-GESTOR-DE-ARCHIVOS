"""
Handlers para las operaciones de ordenamiento y comparación
"""
import io
import os
from contextlib import redirect_stdout
import flet as ft
from flet_core import colors, icons

import io
import contextlib
from io import StringIO
from contextlib import redirect_stdout

import flet as ft
from flet_core import colors, icons
from utils import storage
from utils.paths import get_output_path, get_relative_output_path, get_data_path
from utils.notificaciones import mostrar_notificacion, mostrar_notificacion_con_detalles

def crear_handler_ordenar_moderno(
    ruta_archivo_actual,
    nombre_archivo,
    formato_archivo,
    ruta_guardado,
    resultado_ordenar,
    log_ordenador,
    page,
    ordenar_columnas_func
):
    """
    Crea el handler para el botón de ordenar con el nuevo formato de guardado
    
    Args:
        ruta_archivo_actual: Diccionario con la ruta del archivo actual
        nombre_archivo: TextField con el nombre del archivo (sin extensión)
        formato_archivo: Dropdown con el formato (csv, xlsx)
        ruta_guardado: TextField con la ruta donde guardar
        resultado_ordenar: Text para mostrar el resultado
        log_ordenador: TextField para mostrar los logs
        page: Página de Flet
        ordenar_columnas_func: Función de ordenar_columnas del módulo
    
    Returns:
        Función handler
    """
    def btn_ordenar_click(e):
        if not ruta_archivo_actual["path"]:
            resultado_ordenar.value = "❌ Selecciona un archivo"
            resultado_ordenar.color = colors.RED
            page.update()
            return
        
        resultado_ordenar.value = "⏳ Procesando..."
        resultado_ordenar.color = colors.ORANGE
        page.update()
        
        try:
            # Construir nombre completo del archivo
            nombre = nombre_archivo.value if nombre_archivo.value else "archivo_ordenado"
            formato = formato_archivo.value if formato_archivo.value else "csv"
            ruta = ruta_guardado.value if ruta_guardado.value else "output/"
            
            # Convertir ruta relativa a absoluta
            ruta_absoluta = get_relative_output_path(ruta)
            
            # Construir ruta completa del archivo
            archivo_completo = f"{ruta_absoluta}{os.sep}{nombre}.{formato}"
            
            output = io.StringIO()
            with redirect_stdout(output):
                ordenar_columnas_func(ruta_archivo_actual["path"], archivo_completo)
            
            log_ordenador.value = output.getvalue()
            resultado_ordenar.value = f"✅ Archivo ordenado: {archivo_completo}"
            resultado_ordenar.color = colors.GREEN
            
            # Notificación de éxito
            mostrar_notificacion_con_detalles(
                page,
                "Archivo ordenado exitosamente",
                f"Se guardó en: {archivo_completo}",
                tipo="success"
            )
        except FileNotFoundError:
            resultado_ordenar.value = f"❌ Archivo no encontrado"
            resultado_ordenar.color = colors.RED
            log_ordenador.value = f"Error: No se encontró el archivo '{ruta_archivo_actual['path']}'"
        except Exception as ex:
            resultado_ordenar.value = f"❌ Error al procesar"
            resultado_ordenar.color = colors.RED
            log_ordenador.value = f"Error: {str(ex)}"
        
        page.update()
    
    return btn_ordenar_click

def crear_handler_ordenar(ruta_archivo_actual, archivo_salida, resultado_ordenar, log_ordenador, page, ordenar_columnas_func):
    """
    Crea el handler para el botón de ordenar (versión antigua - mantenida para compatibilidad)
    
    Args:
        ruta_archivo_actual: Diccionario con la ruta del archivo actual
        archivo_salida: TextField con el nombre de salida
        resultado_ordenar: Text para mostrar el resultado
        log_ordenador: TextField para mostrar los logs
        page: Página de Flet
        ordenar_columnas_func: Función de ordenar_columnas del módulo
    
    Returns:
        Función handler
    """
    def btn_ordenar_click(e):
        if not ruta_archivo_actual["path"] or not archivo_salida.value:
            resultado_ordenar.value = "❌ Selecciona un archivo y especifica nombre de salida"
            resultado_ordenar.color = colors.RED
            page.update()
            return
        
        resultado_ordenar.value = "⏳ Procesando..."
        resultado_ordenar.color = colors.ORANGE
        page.update()
        
        try:
            output = io.StringIO()
            with redirect_stdout(output):
                ordenar_columnas_func(ruta_archivo_actual["path"], "output/" + archivo_salida.value)
            
            log_ordenador.value = output.getvalue()
            resultado_ordenar.value = f"✅ Archivo ordenado: output/{archivo_salida.value}"
            resultado_ordenar.color = colors.GREEN
        except FileNotFoundError:
            resultado_ordenar.value = f"❌ Archivo no encontrado"
            resultado_ordenar.color = colors.RED
            log_ordenador.value = f"Error: No se encontró el archivo '{ruta_archivo_actual['path']}'"
        except Exception as ex:
            resultado_ordenar.value = f"❌ Error al procesar"
            resultado_ordenar.color = colors.RED
            log_ordenador.value = f"Error: {str(ex)}"
        
        page.update()
    
    return btn_ordenar_click

def crear_handler_comparar(
    ruta_archivo_actual, 
    resultado_comparar, 
    log_comparador, 
    page, 
    comparar_csv_func,
    extraer_estructura_func=None,
    comparar_con_estructura_func=None
):
    """
    Crea el handler para el botón de comparar (DEPRECADO - usar nuevos handlers)
    
    Args:
        ruta_archivo_actual: Diccionario con la ruta del archivo actual
        resultado_comparar: Text para mostrar el resultado
        log_comparador: TextField para mostrar los logs
        page: Página de Flet
        comparar_csv_func: Función de comparar_csv del módulo
        extraer_estructura_func: Función para extraer estructura (opcional)
        comparar_con_estructura_func: Función para comparar con estructura (opcional)
    
    Returns:
        Función handler
    """
    def btn_comparar_click(e):
        if not ruta_archivo_actual["path"]:
            resultado_comparar.value = "❌ Selecciona un archivo"
            resultado_comparar.color = colors.RED
            page.update()
            return
        
        resultado_comparar.value = "⏳ Comparando..."
        resultado_comparar.color = colors.ORANGE
        page.update()
        
        try:
            output = io.StringIO()
            with redirect_stdout(output):
                comparar_csv_func("data/Formato_LCCHub.csv", ruta_archivo_actual["path"])
            
            log_comparador.value = output.getvalue()
            resultado_comparar.value = "✅ Comparación completada"
            resultado_comparar.color = colors.GREEN
        except FileNotFoundError as fe:
            resultado_comparar.value = f"❌ Archivo no encontrado"
            resultado_comparar.color = colors.RED
            log_comparador.value = f"Error: {str(fe)}"
        except Exception as ex:
            resultado_comparar.value = f"❌ Error al comparar"
            resultado_comparar.color = colors.RED
            log_comparador.value = f"Error: {str(ex)}"
        
        page.update()
    
    return btn_comparar_click

def crear_handler_comparar_con_referencia(
    ruta_archivo_actual,
    ruta_archivo_referencia,
    resultado_comparar,
    log_comparador,
    page,
    comparar_csv_func
):
    """
    Handler para comparar archivo actual con archivo de referencia
    
    Args:
        ruta_archivo_actual: Diccionario con la ruta del archivo actual (izquierda)
        ruta_archivo_referencia: Diccionario con la ruta del archivo de referencia
        resultado_comparar: Text para mostrar resultado
        log_comparador: TextField para logs
        page: Página de Flet
        comparar_csv_func: Función de comparar_csv
    """
    def btn_comparar_click(e):
        if not ruta_archivo_actual["path"]:
            resultado_comparar.value = "❌ Selecciona un archivo (izquierda)"
            resultado_comparar.color = colors.RED
            page.update()
            return
        
        if not ruta_archivo_referencia["path"]:
            resultado_comparar.value = "❌ Selecciona un archivo de referencia"
            resultado_comparar.color = colors.RED
            page.update()
            return
        
        resultado_comparar.value = "⏳ Comparando archivos..."
        resultado_comparar.color = colors.ORANGE
        page.update()
        
        try:
            output = io.StringIO()
            with redirect_stdout(output):
                comparar_csv_func(
                    ruta_archivo_referencia["path"],
                    ruta_archivo_actual["path"]
                )
            
            log_comparador.value = output.getvalue()
            resultado_comparar.value = "✅ Comparación completada"
            resultado_comparar.color = colors.GREEN
        except FileNotFoundError as fe:
            resultado_comparar.value = f"❌ Archivo no encontrado"
            resultado_comparar.color = colors.RED
            log_comparador.value = f"Error: {str(fe)}"
        except Exception as ex:
            resultado_comparar.value = f"❌ Error al comparar"
            resultado_comparar.color = colors.RED
            log_comparador.value = f"Error: {str(ex)}"
        
        page.update()
    
    return btn_comparar_click

def crear_handler_cargar_formato(
    archivo_formato_text,
    resultado_comparar,
    log_comparador,
    page,
    extraer_estructura_func
):
    """
    Handler para cargar un archivo de formato personalizado
    
    Args:
        archivo_formato_text: Text para mostrar archivo cargado
        resultado_comparar: Text para resultado
        log_comparador: TextField para logs
        page: Página de Flet
        extraer_estructura_func: Función para extraer estructura
    """
    def seleccionar_archivo(e: ft.FilePickerResultEvent):
        if e.files:
            ruta = e.files[0].path
            try:
                # Extraer y guardar estructura
                estructura = extraer_estructura_func(ruta)
                storage.guardar_estructura_base(page, estructura)
                
                # Actualizar UI
                archivo_formato_text.value = f"✅ {estructura['nombre_archivo']}"
                archivo_formato_text.color = colors.GREEN_700
                resultado_comparar.value = "✅ Formato cargado"
                resultado_comparar.color = colors.GREEN
                log_comparador.value = (
                    f"📋 Formato cargado: {estructura['nombre_archivo']}\n"
                    f"📊 Columnas: {estructura['total_columnas']}\n"
                    f"📅 Fecha: {estructura['fecha']}"
                )
                
                # Notificación de éxito
                mostrar_notificacion_con_detalles(
                    page,
                    "Formato cargado exitosamente",
                    [f"Archivo: {estructura['nombre_archivo']}", f"Columnas: {estructura['total_columnas']}"],
                    tipo="success"
                )
            except Exception as ex:
                resultado_comparar.value = "❌ Error al cargar formato"
                resultado_comparar.color = colors.RED
                log_comparador.value = f"Error: {str(ex)}"
            page.update()
    
    picker = ft.FilePicker(on_result=seleccionar_archivo)
    page.overlay.append(picker)
    page.update()
    
    def btn_click(e):
        picker.pick_files(
            dialog_title="Seleccionar archivo de formato",
            allowed_extensions=["csv", "xlsx", "xls"],
            allow_multiple=False
        )
    
    return btn_click

def crear_handler_usar_formato_default(
    archivo_formato_text,
    resultado_comparar,
    log_comparador,
    page,
    extraer_estructura_func
):
    """
    Handler para usar el formato por defecto (Formato_LCCHub.csv)
    
    Args:
        archivo_formato_text: Text para mostrar archivo cargado
        resultado_comparar: Text para resultado
        log_comparador: TextField para logs
        page: Página de Flet
        extraer_estructura_func: Función para extraer estructura
    """
    def btn_click(e):
        resultado_comparar.value = "⏳ Cargando formato por defecto..."
        resultado_comparar.color = colors.ORANGE
        page.update()
        
        try:
            ruta_formato = get_data_path("Formato_LCCHub.csv")
            estructura = extraer_estructura_func(ruta_formato)
            storage.guardar_estructura_base(page, estructura)
            
            archivo_formato_text.value = f"✅ Formato_LCCHub.csv (Por defecto)"
            archivo_formato_text.color = colors.INDIGO_700
            resultado_comparar.value = "✅ Formato por defecto cargado"
            resultado_comparar.color = colors.GREEN
            log_comparador.value = (
                f"📋 Formato por defecto cargado\n"
                f"📊 Columnas: {estructura['total_columnas']}\n"
                f"📅 Fecha: {estructura['fecha']}\n\n"
                f"💡 Este es el formato estándar de LCC Hub"
            )
            
            # Notificación de éxito
            mostrar_notificacion(
                page,
                "Formato estándar LCC Hub cargado",
                tipo="success"
            )
        except FileNotFoundError:
            resultado_comparar.value = "❌ Archivo no encontrado"
            resultado_comparar.color = colors.RED
            log_comparador.value = f"Error: No se encontró {get_data_path('Formato_LCCHub.csv')}"
        except Exception as ex:
            resultado_comparar.value = "❌ Error al cargar"
            resultado_comparar.color = colors.RED
            log_comparador.value = f"Error: {str(ex)}"
        
        page.update()
    
    return btn_click

def crear_handler_comparar_con_estructura(
    ruta_archivo_actual,
    resultado_comparar,
    log_comparador,
    page,
    comparar_con_estructura_func
):
    """
    Handler para comparar archivo actual con estructura guardada
    
    Args:
        ruta_archivo_actual: Diccionario con la ruta del archivo actual
        resultado_comparar: Text para resultado
        log_comparador: TextField para logs
        page: Página de Flet
        comparar_con_estructura_func: Función de comparar_con_estructura
    """
    def btn_click(e):
        if not ruta_archivo_actual["path"]:
            resultado_comparar.value = "❌ Selecciona un archivo (izquierda)"
            resultado_comparar.color = colors.RED
            page.update()
            return
        
        # Verificar si hay estructura cargada
        estructura_base = storage.obtener_estructura_base(page)
        if not estructura_base:
            resultado_comparar.value = "❌ No hay formato cargado"
            resultado_comparar.color = colors.RED
            log_comparador.value = (
                "⚠️ No hay formato de referencia cargado\n\n"
                "Usa uno de estos botones:\n"
                "• 'Usar Formato_LCCHub.csv' para el formato por defecto\n"
                "• 'Cargar Otro Formato' para usar un archivo personalizado"
            )
            page.update()
            return
        
        resultado_comparar.value = "⏳ Comparando con estructura..."
        resultado_comparar.color = colors.ORANGE
        page.update()
        
        try:
            output = io.StringIO()
            with redirect_stdout(output):
                comparar_con_estructura_func(ruta_archivo_actual["path"], estructura_base)
            
            log_comparador.value = output.getvalue()
            resultado_comparar.value = "✅ Comparación completada"
            resultado_comparar.color = colors.GREEN
        except Exception as ex:
            resultado_comparar.value = "❌ Error al comparar"
            resultado_comparar.color = colors.RED
            log_comparador.value = f"Error: {str(ex)}"
        
        page.update()
    
    return btn_click

def crear_handler_ver_estructura(
    resultado_comparar,
    log_comparador,
    page
):
    """
    Handler para ver la estructura cargada actualmente
    
    Args:
        resultado_comparar: Text para resultado
        log_comparador: TextField para logs
        page: Página de Flet
    """
    def btn_click(e):
        estructura_base = storage.obtener_estructura_base(page)
        
        if not estructura_base:
            resultado_comparar.value = "❌ No hay formato cargado"
            resultado_comparar.color = colors.RED
            log_comparador.value = "⚠️ No hay ninguna estructura de formato cargada"
            page.update()
            return
        
        log_comparador.value = (
            f"📋 Estructura de Formato Cargada\n"
            f"{'='*50}\n"
            f"📄 Archivo: {estructura_base['nombre_archivo']}\n"
            f"📊 Total columnas: {estructura_base['total_columnas']}\n"
            f"📅 Cargado el: {estructura_base['fecha']}\n\n"
            f"📑 Columnas:\n" + 
            "\n".join(f"  {i+1:2d}. {col}" for i, col in enumerate(estructura_base['columnas']))
        )
        resultado_comparar.value = "ℹ️ Estructura mostrada"
        resultado_comparar.color = colors.BLUE_700
        page.update()
    
    return btn_click


def crear_handler_limpiar(
    ruta_archivo_actual,
    nombre_archivo,
    formato_archivo,
    ruta_guardado,
    resultado_limpiar,
    log_limpiar,
    page,
    limpiar_materias_func
):
    """
    Crea el handler para el botón de limpiar datos
    
    Args:
        ruta_archivo_actual: Diccionario con la ruta del archivo actual
        nombre_archivo: TextField con el nombre del archivo (sin extensión)
        formato_archivo: Dropdown con el formato (csv, xlsx)
        ruta_guardado: TextField con la ruta donde guardar
        resultado_limpiar: Text para mostrar el resultado
        log_limpiar: TextField para mostrar los logs
        page: Página de Flet
        limpiar_materias_func: Función de limpiar_materias del módulo
    
    Returns:
        Función handler
    """
    def btn_limpiar_click(e):
        if not ruta_archivo_actual["path"]:
            resultado_limpiar.value = "❌ Selecciona un archivo"
            resultado_limpiar.color = colors.RED
            page.update()
            return
        
        resultado_limpiar.value = "⏳ Limpiando datos..."
        resultado_limpiar.color = colors.ORANGE
        log_limpiar.value = "Iniciando limpieza de datos...\n"
        page.update()
        
        try:
            # Construir nombre completo del archivo
            nombre = nombre_archivo.value if nombre_archivo.value else "archivo_limpio"
            formato = formato_archivo.value if formato_archivo.value else "csv"
            ruta = ruta_guardado.value if ruta_guardado.value else "output/"
            
            # Convertir ruta relativa a absoluta
            ruta_absoluta = get_relative_output_path(ruta)
            
            # Construir ruta completa del archivo
            archivo_completo = f"{ruta_absoluta}{os.sep}{nombre}.{formato}"
            
            # Función callback para actualizar logs en tiempo real
            def log_callback(mensaje):
                log_limpiar.value += mensaje + "\n"
                page.update()
            
            # Ejecutar limpieza
            mensaje = limpiar_materias_func(
                ruta_archivo_actual["path"],
                archivo_completo,
                log_callback
            )
            
            resultado_limpiar.value = f"✅ Limpieza completada"
            resultado_limpiar.color = colors.GREEN
            
            # Notificación de éxito
            mostrar_notificacion_con_detalles(
                page,
                "Limpieza completada exitosamente",
                f"Se guardó en: {archivo_completo}",
                tipo="success"
            )
            
        except FileNotFoundError:
            resultado_limpiar.value = f"❌ Archivo no encontrado"
            resultado_limpiar.color = colors.RED
            log_limpiar.value += f"\n❌ Error: No se encontró el archivo '{ruta_archivo_actual['path']}'"
        except Exception as ex:
            resultado_limpiar.value = f"❌ Error al limpiar"
            resultado_limpiar.color = colors.RED
            log_limpiar.value += f"\n❌ Error: {str(ex)}"
        
        page.update()
    
    return btn_limpiar_click
