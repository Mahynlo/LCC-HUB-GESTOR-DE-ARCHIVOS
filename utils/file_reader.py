"""
Utilidades para lectura de archivos CSV y Excel
"""
import pandas as pd
import os

def detectar_tipo_archivo(ruta):
    """
    Detecta el tipo de archivo por su extensión
    
    Returns:
        str: 'csv', 'excel', o 'desconocido'
    """
    _, extension = os.path.splitext(ruta.lower())
    
    if extension == '.csv':
        return 'csv'
    elif extension in ['.xlsx', '.xlsm', '.xls']:
        return 'excel'
    else:
        return 'desconocido'

def leer_archivo_universal(ruta, sheet_name=0):
    """
    Lee archivos CSV o Excel de forma universal
    
    Args:
        ruta: Ruta del archivo a leer
        sheet_name: Nombre o índice de la hoja (solo para Excel)
                   0 = primera hoja (default)
                   'nombre' = hoja específica
                   None = todas las hojas (retorna dict)
    
    Returns:
        pandas.DataFrame: Datos del archivo
    
    Raises:
        ValueError: Si el formato no es soportado
        FileNotFoundError: Si el archivo no existe
    """
    if not os.path.exists(ruta):
        raise FileNotFoundError(f"El archivo no existe: {ruta}")
    
    tipo = detectar_tipo_archivo(ruta)
    
    if tipo == 'csv':
        return leer_csv_seguro(ruta)
    elif tipo == 'excel':
        return leer_excel_seguro(ruta, sheet_name)
    else:
        raise ValueError(f"Formato de archivo no soportado: {os.path.splitext(ruta)[1]}")

def leer_csv_seguro(path):
    """
    Intenta leer un CSV con utf-8, si falla usa latin1.
    Maneja archivos con líneas inconsistentes y problemas de formato.
    
    Args:
        path: Ruta del archivo CSV
    
    Returns:
        pandas.DataFrame
    """
    # Intento 1: UTF-8 con motor C (más rápido)
    try:
        return pd.read_csv(path, encoding="utf-8", low_memory=False, on_bad_lines='skip')
    except UnicodeDecodeError:
        print("⚠️ UTF-8 falló, intentando con Latin1...")
    except Exception as e:
        if "Buffer overflow" in str(e) or "malformed" in str(e):
            print(f"⚠️ Archivo con problemas de formato detectado")
        else:
            print(f"⚠️ Error al leer CSV: {str(e)}")
    
    # Intento 2: Latin1 con motor C
    try:
        return pd.read_csv(path, encoding="latin1", low_memory=False, on_bad_lines='skip')
    except Exception as e:
        print(f"⚠️ Motor C falló, intentando con motor Python (más lento pero más tolerante)...")
    
    # Intento 3: Motor Python (más tolerante) con UTF-8
    try:
        return pd.read_csv(
            path, 
            encoding="utf-8",
            engine='python',
            on_bad_lines='skip',
            sep=',',
            quoting=1  # QUOTE_ALL
        )
    except (UnicodeDecodeError, Exception):
        print("⚠️ UTF-8 con motor Python falló, intentando Latin1...")
    
    # Intento 4: Motor Python con Latin1 (último recurso)
    try:
        df = pd.read_csv(
            path, 
            encoding="latin1",
            engine='python',
            on_bad_lines='skip',
            sep=',',
            quoting=1
        )
        print("✅ Archivo leído con motor Python y Latin1 (líneas problemáticas omitidas)")
        return df
    except Exception as e:
        print(f"❌ Error crítico al leer archivo: {str(e)}")
        print("💡 Sugerencia: El archivo puede estar corrupto o tener un formato no estándar")
        raise

def leer_excel_seguro(path, sheet_name=0):
    """
    Lee archivos Excel (xlsx, xlsm, xls)
    
    Args:
        path: Ruta del archivo Excel
        sheet_name: Nombre o índice de la hoja (0 = primera hoja)
    
    Returns:
        pandas.DataFrame
    """
    try:
        # Primero intentar con openpyxl (para .xlsx y .xlsm)
        df = pd.read_excel(path, sheet_name=sheet_name, engine='openpyxl')
        print(f"✅ Archivo Excel leído correctamente (hoja: {sheet_name})")
        return df
    except Exception as e:
        # Si falla, intentar con xlrd (para .xls antiguos)
        try:
            df = pd.read_excel(path, sheet_name=sheet_name, engine='xlrd')
            print(f"✅ Archivo Excel leído correctamente con xlrd (hoja: {sheet_name})")
            return df
        except Exception as e2:
            print(f"❌ Error al leer Excel: {str(e)}")
            print(f"❌ Error con xlrd: {str(e2)}")
            raise

def guardar_archivo_universal(df, ruta, formato=None):
    """
    Guarda DataFrame en CSV o Excel según la extensión
    
    Args:
        df: DataFrame a guardar
        ruta: Ruta donde guardar
        formato: 'csv' o 'excel' (si None, se detecta por extensión)
    
    Note:
        Los archivos .xlsm se guardan como .xlsx porque pandas no puede crear archivos con macros
    """
    import os
    
    if formato is None:
        tipo = detectar_tipo_archivo(ruta)
    else:
        tipo = formato
    
    if tipo == 'csv':
        df.to_csv(ruta, index=False, encoding="utf-8-sig")
        print(f"💾 Archivo CSV guardado: {ruta}")
    elif tipo == 'excel':
        # Si la extensión es .xlsm, cambiar a .xlsx y avisar
        if ruta.lower().endswith('.xlsm'):
            print("⚠️ Nota: Los archivos .xlsm no pueden contener macros cuando se crean con pandas")
            print("⚠️ Guardando como .xlsx en su lugar...")
            ruta = ruta[:-5] + '.xlsx'  # Cambiar .xlsm por .xlsx
        
        # Crear la carpeta si no existe
        carpeta = os.path.dirname(ruta)
        if carpeta and not os.path.exists(carpeta):
            os.makedirs(carpeta)
        
        df.to_excel(ruta, index=False, engine='openpyxl')
        print(f"💾 Archivo Excel guardado: {ruta}")
    else:
        # Por defecto guardar como CSV
        df.to_csv(ruta, index=False, encoding="utf-8-sig")
        print(f"💾 Archivo guardado como CSV: {ruta}")

def listar_hojas_excel(ruta):
    """
    Lista todas las hojas disponibles en un archivo Excel
    
    Args:
        ruta: Ruta del archivo Excel
    
    Returns:
        list: Lista de nombres de hojas
    """
    try:
        xls = pd.ExcelFile(ruta, engine='openpyxl')
        return xls.sheet_names
    except:
        try:
            xls = pd.ExcelFile(ruta, engine='xlrd')
            return xls.sheet_names
        except Exception as e:
            print(f"❌ Error al listar hojas: {str(e)}")
            return []

def obtener_info_archivo(ruta):
    """
    Obtiene información del archivo
    
    Returns:
        dict: Información del archivo
    """
    tipo = detectar_tipo_archivo(ruta)
    info = {
        'tipo': tipo,
        'extension': os.path.splitext(ruta)[1],
        'existe': os.path.exists(ruta),
    }
    
    if tipo == 'excel' and info['existe']:
        info['hojas'] = listar_hojas_excel(ruta)
        info['num_hojas'] = len(info['hojas'])
    
    return info
