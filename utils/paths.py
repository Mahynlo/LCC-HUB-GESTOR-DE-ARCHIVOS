"""
Utilidades para manejo de rutas en modo desarrollo y compilado
"""
import os
import sys

def get_base_path():
    """
    Obtiene la ruta base de la aplicación.
    En desarrollo: directorio del script
    En ejecutable: directorio del ejecutable (_MEIPASS para PyInstaller)
    """
    if getattr(sys, 'frozen', False):
        # Modo compilado con PyInstaller
        return sys._MEIPASS
    else:
        # Modo desarrollo
        return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def get_data_path(filename=""):
    """
    Obtiene la ruta a la carpeta 'data' o un archivo dentro de ella.
    
    Args:
        filename: Nombre del archivo (opcional)
    
    Returns:
        Ruta completa al directorio data o al archivo
    """
    base = get_base_path()
    data_dir = os.path.join(base, "data")
    
    if filename:
        return os.path.join(data_dir, filename)
    return data_dir

def get_output_path(filename=""):
    """
    Obtiene la ruta a la carpeta 'output' o un archivo dentro de ella.
    Crea la carpeta si no existe.
    
    Args:
        filename: Nombre del archivo (opcional)
    
    Returns:
        Ruta completa al directorio output o al archivo
    """
    if getattr(sys, 'frozen', False):
        # En modo compilado, guardar en el directorio del ejecutable
        output_dir = os.path.join(os.path.dirname(sys.executable), "output")
    else:
        # En modo desarrollo, usar la carpeta output del proyecto
        base = get_base_path()
        output_dir = os.path.join(base, "output")
    
    # Crear directorio si no existe
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    if filename:
        return os.path.join(output_dir, filename)
    return output_dir

def get_storage_path():
    """
    Obtiene la ruta para almacenamiento temporal de datos.
    Crea la carpeta si no existe.
    
    Returns:
        Ruta completa al directorio storage/temp
    """
    if getattr(sys, 'frozen', False):
        # En modo compilado, usar directorio del usuario
        import tempfile
        storage_dir = os.path.join(tempfile.gettempdir(), "LCCHub_DataManager")
    else:
        # En modo desarrollo, usar carpeta storage del proyecto
        base = get_base_path()
        storage_dir = os.path.join(base, "storage", "temp")
    
    # Crear directorio si no existe
    if not os.path.exists(storage_dir):
        os.makedirs(storage_dir)
    
    return storage_dir

def get_assets_path(filename=""):
    """
    Obtiene la ruta a la carpeta 'assets' o un archivo dentro de ella.
    
    Args:
        filename: Nombre del archivo (opcional)
    
    Returns:
        Ruta completa al directorio assets o al archivo
    """
    base = get_base_path()
    assets_dir = os.path.join(base, "assets")
    
    if filename:
        return os.path.join(assets_dir, filename)
    return assets_dir

def normalize_path(path):
    """
    Normaliza una ruta para el sistema operativo actual.
    Convierte '/' y '\\' según corresponda.
    
    Args:
        path: Ruta a normalizar
    
    Returns:
        Ruta normalizada
    """
    return os.path.normpath(path)

def ensure_directory_exists(path):
    """
    Asegura que un directorio exista, creándolo si es necesario.
    
    Args:
        path: Ruta del directorio
    """
    if not os.path.exists(path):
        os.makedirs(path)

def get_relative_output_path(user_input):
    """
    Convierte una ruta relativa ingresada por el usuario en una ruta absoluta.
    Si el usuario ingresa "output/" o una ruta relativa, la convierte a absoluta.
    Si ingresa una ruta absoluta, la devuelve tal cual.
    
    Args:
        user_input: Ruta ingresada por el usuario
    
    Returns:
        Ruta absoluta normalizada
    """
    if not user_input:
        return get_output_path()
    
    # Si es ruta absoluta, devolverla
    if os.path.isabs(user_input):
        return normalize_path(user_input)
    
    # Si es "output" o "output/", usar la función get_output_path
    if user_input.strip().lower().startswith("output"):
        return get_output_path()
    
    # Si es otra ruta relativa, basarla desde el directorio del ejecutable/script
    if getattr(sys, 'frozen', False):
        base = os.path.dirname(sys.executable)
    else:
        base = get_base_path()
    
    return normalize_path(os.path.join(base, user_input))
