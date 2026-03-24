"""
Campos de entrada para el extractor
Define todos los campos de texto y controles de entrada
"""
import flet as ft
from flet_core import colors, icons


def crear_campos_extractor():
    """Crea los campos para el tab de extractor (Solo Columnas y Solo Filas)"""
    columnas_extraer = ft.TextField(
        label="Columnas a extraer (separadas por coma)",
        hint_text="Ej: NOMBRE,EXPEDIENTE,CORREO",
        multiline=True,
        min_lines=2,
        max_lines=3,
    )
    
    expedientes_buscar = ft.TextField(
        label="Expedientes a buscar (separados por coma)",
        hint_text="Ej: 123456,789012,345678",
        multiline=True,
        min_lines=2,
        max_lines=3,
    )
    
    nombres_buscar = ft.TextField(
        label="Nombres a buscar (separados por coma)",
        hint_text="Ej: Juan Pérez,María López",
        multiline=True,
        min_lines=2,
        max_lines=3,
    )
    
    # Campos para archivo de salida (compartidos entre ambas secciones)
    nombre_archivo_extractor = ft.TextField(
        label="Nombre del archivo (sin extensión)",
        hint_text="Ej: columnas_extraidas",
        value="columnas_extraidas",
        expand=True,
    )
    
    formato_archivo_extractor = ft.Dropdown(
        label="Formato",
        width=150,
        value="csv",
        options=[
            ft.dropdown.Option("csv", "CSV (.csv)"),
            ft.dropdown.Option("xlsx", "Excel (.xlsx)"),
        ],
    )
    
    ruta_guardado_extractor = ft.TextField(
        label="Guardar en",
        hint_text="Selecciona una carpeta...",
        value="output/",
        read_only=True,
        expand=True,
    )
    
    picker_guardado_extractor = {"picker": None}
    
    return (columnas_extraer, expedientes_buscar, nombres_buscar, 
            nombre_archivo_extractor, formato_archivo_extractor, 
            ruta_guardado_extractor, picker_guardado_extractor)


def crear_campos_extractor_combinado(columnas_iniciales="", criterios_iniciales=""):
    """
    Crea los campos para extracción combinada con valores iniciales
    
    Args:
        columnas_iniciales: Valor inicial para el campo de columnas
        criterios_iniciales: Valor inicial para el campo de criterios
    """
    columnas_extraer_combo = ft.TextField(
        label="Columnas a extraer (separadas por coma)",
        hint_text="Ej: NOMBRE,EXPEDIENTE,CORREO",
        value=columnas_iniciales,
        multiline=True,
        min_lines=2,
        max_lines=3,
    )
    
    # Función para convertir automáticamente formato de tabla a EXPEDIENTE|NOMBRE
    def convertir_formato_tabla(texto):
        """
        Convierte texto pegado desde Excel (con tabs) al formato EXPEDIENTE|NOMBRE
        También maneja CSV con comas o punto y coma
        """
        if not texto or not texto.strip():
            return texto
            
        lineas = texto.strip().split('\n')
        lineas_convertidas = []
        
        for linea in lineas:
            linea = linea.strip()
            if not linea:
                continue
            
            # Detectar separador (tab, coma, punto y coma)
            if '\t' in linea:
                # Excel usa tabs
                partes = linea.split('\t')
            elif ',' in linea and '|' not in linea:
                # CSV con comas (solo si no tiene pipes)
                partes = linea.split(',')
            elif ';' in linea and '|' not in linea:
                # CSV con punto y coma
                partes = linea.split(';')
            else:
                # Ya está en formato correcto o es formato manual
                lineas_convertidas.append(linea)
                continue
            
            # Limpiar partes
            partes = [p.strip() for p in partes if p.strip()]
            
            # Si tiene al menos 2 columnas, usar las primeras 2
            if len(partes) >= 2:
                expediente = partes[0].strip()
                nombre = partes[1].strip()
                
                # Saltar encabezados comunes
                if expediente.upper() in ['EXPEDIENTE', 'EXP', 'ID'] and nombre.upper() in ['NOMBRE', 'NAME']:
                    continue
                
                lineas_convertidas.append(f"{expediente}|{nombre}")
            elif len(partes) == 1:
                # Solo una columna, dejar como está
                lineas_convertidas.append(partes[0])
        
        return '\n'.join(lineas_convertidas)
    
    # Manejador para auto-conversión al cambiar el texto
    def on_criterios_change(e):
        # Solo convertir si el texto tiene tabs, comas o punto y coma
        texto = e.control.value
        if texto and ('\t' in texto or (',' in texto and '|' not in texto) or (';' in texto and '|' not in texto)):
            texto_convertido = convertir_formato_tabla(texto)
            if texto_convertido != texto:
                e.control.value = texto_convertido
                e.control.update()
    
    # Campo mejorado para criterios con formato de tabla
    criterios_busqueda_combo = ft.TextField(
        label="Criterios de búsqueda por EXPEDIENTE (¡Pega directamente desde Excel!)",
        value=criterios_iniciales,
        hint_text="⚠️ La búsqueda se hace SOLO por EXPEDIENTE (columna izquierda)\nEl NOMBRE es solo informativo/referencia\n\nPuedes:\n• Pegar desde Excel: Se convierte automáticamente ✨\n• Escribir: EXPEDIENTE|NOMBRE (uno por línea)\n• Cargar archivo con botón de abajo\n\nEjemplo:\n123456|Juan Pérez García\n789012|María López Martínez",
        multiline=True,
        min_lines=8,
        max_lines=15,
        text_size=12,
        on_change=on_criterios_change,
    )
    
    # Referencia para el FilePicker de criterios
    picker_criterios_combo = {"picker": None}
    
    # Campo para el nombre del archivo (sin extensión)
    nombre_archivo_combo = ft.TextField(
        label="Nombre del archivo (sin extensión)",
        hint_text="Ej: datos_filtrados",
        value="datos_filtrados",
        expand=True,
    )
    
    # Dropdown para elegir el formato
    formato_archivo_combo = ft.Dropdown(
        label="Formato",
        width=150,
        value="csv",
        options=[
            ft.dropdown.Option("csv", "CSV (.csv)"),
            ft.dropdown.Option("xlsx", "Excel (.xlsx)"),
        ],
    )
    
    # Campo para mostrar la ruta seleccionada
    ruta_guardado_combo = ft.TextField(
        label="Guardar en",
        hint_text="Selecciona una carpeta...",
        value="output/",
        read_only=True,
        expand=True,
    )
    
    # Referencia para el FilePicker
    picker_guardado_combo = {"picker": None}
    
    return (
        columnas_extraer_combo, 
        criterios_busqueda_combo, 
        nombre_archivo_combo,
        formato_archivo_combo,
        ruta_guardado_combo,
        picker_guardado_combo,
        picker_criterios_combo
    )
