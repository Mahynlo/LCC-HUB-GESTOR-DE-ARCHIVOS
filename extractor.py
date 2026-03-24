import pandas as pd
from utils.file_reader import leer_archivo_universal, guardar_archivo_universal, leer_csv_seguro

def extraer_columnas(archivo_entrada, columnas, archivo_salida):
    """
    Extrae columnas específicas de un archivo CSV o Excel
    
    Args:
        archivo_entrada: Ruta del archivo a procesar (CSV o Excel)
        columnas: Lista de nombres de columnas a extraer
        archivo_salida: Ruta donde guardar el resultado
    """
    print("\n=== Extracción de Columnas ===")
    
    df = leer_archivo_universal(archivo_entrada)
    columnas_disponibles = list(df.columns)
    
    print(f"📊 El archivo tiene {len(columnas_disponibles)} columnas.")
    print(f"🎯 Se solicitaron {len(columnas)} columnas.\n")
    
    # Verificar qué columnas existen
    columnas_encontradas = []
    columnas_no_encontradas = []
    
    for col in columnas:
        if col in columnas_disponibles:
            columnas_encontradas.append(col)
        else:
            columnas_no_encontradas.append(col)
    
    if columnas_no_encontradas:
        print(f"⚠️ Columnas NO encontradas: {columnas_no_encontradas}\n")
    
    if not columnas_encontradas:
        print("❌ No se encontró ninguna de las columnas solicitadas.")
        return
    
    print(f"✅ Columnas encontradas ({len(columnas_encontradas)}): {columnas_encontradas}\n")
    
    # Extraer solo las columnas encontradas
    df_extraido = df[columnas_encontradas]
    
    # Guardar resultado (detecta automáticamente el formato)
    guardar_archivo_universal(df_extraido, archivo_salida)
    print(f"� {len(columnas_encontradas)} columnas y {len(df_extraido)} filas guardadas\n")
    
    # Mostrar muestra de datos
    print("=== Muestra de datos (primeras 3 filas) ===")
    from tabulate import tabulate
    print(tabulate(df_extraido.head(3), headers='keys', tablefmt='simple', showindex=False))


def extraer_filas_por_criterio(archivo_entrada, expedientes=None, nombres=None, archivo_salida=None):
    """
    Extrae filas completas basándose en EXPEDIENTE y/o NOMBRE
    
    Args:
        archivo_entrada: Ruta del archivo a procesar (CSV o Excel)
        expedientes: Lista de expedientes a buscar (opcional)
        nombres: Lista de nombres a buscar (opcional)
        archivo_salida: Ruta donde guardar el resultado (opcional)
    """
    print("\n=== Extracción de Filas ===")
    
    df = leer_archivo_universal(archivo_entrada)
    
    print(f"📊 El archivo tiene {len(df)} filas y {len(df.columns)} columnas.\n")
    
    # Verificar que existan las columnas necesarias
    if 'EXPEDIENTE' not in df.columns and 'NOMBRE' not in df.columns:
        print("❌ Error: El archivo no contiene las columnas 'EXPEDIENTE' ni 'NOMBRE'")
        return
    
    # Crear filtro
    filtro = pd.Series([False] * len(df))
    
    if expedientes and 'EXPEDIENTE' in df.columns:
        # Convertir expedientes a string para comparación
        expedientes_str = [str(exp).strip() for exp in expedientes]
        filtro_exp = df['EXPEDIENTE'].astype(str).str.strip().isin(expedientes_str)
        filtro = filtro | filtro_exp
        print(f"🔍 Buscando por EXPEDIENTE: {expedientes}")
        print(f"   Coincidencias encontradas: {filtro_exp.sum()}")
    
    if nombres and 'NOMBRE' in df.columns:
        # Búsqueda parcial de nombres (case insensitive)
        filtro_nom = pd.Series([False] * len(df))
        for nombre in nombres:
            nombre_lower = str(nombre).lower().strip()
            filtro_nom = filtro_nom | df['NOMBRE'].astype(str).str.lower().str.contains(nombre_lower, na=False)
        filtro = filtro | filtro_nom
        print(f"🔍 Buscando por NOMBRE: {nombres}")
        print(f"   Coincidencias encontradas: {filtro_nom.sum()}")
    
    # Aplicar filtro
    df_resultado = df[filtro]
    
    print(f"\n✅ Total de filas extraídas: {len(df_resultado)}\n")
    
    if len(df_resultado) == 0:
        print("⚠️ No se encontraron coincidencias con los criterios proporcionados.")
        return
    
    # Guardar si se especificó archivo de salida
    if archivo_salida:
        guardar_archivo_universal(df_resultado, archivo_salida)
    
    # Mostrar resultados
    print("=== Filas Extraídas ===")
    if 'EXPEDIENTE' in df_resultado.columns and 'NOMBRE' in df_resultado.columns:
        print(df_resultado[['EXPEDIENTE', 'NOMBRE']].to_string(index=False))
    else:
        print(df_resultado.head(10).to_string())
    
    return df_resultado
