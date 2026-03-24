import pandas as pd
import re
import os
from datetime import datetime
from utils.file_reader import leer_archivo_universal

def normalizar_patron_repetitivo(formato):
    """
    Normaliza patrones repetitivos para evitar diferencias por cantidad.
    
    Ejemplos:
    - '<WORD> <WORD> <WORD>' → '<WORD>+'  (múltiples palabras separadas por espacio)
    - '<<WORD>>-<<WORD>> <<WORD>>-<<WORD>>' → 'MATERIA'  (lista de materias)
    - '<WORD><<WORD>><WORD>' → '<WORD>'  (palabras con números - STATUS)
    """
    
    # Paso 1: Normalizar guiones múltiples (-- → -)
    formato = re.sub(r'-{2,}', '-', formato)
    
    # Paso 2: Normalizar patrones con # (PRACTICA PROFESIONAL)
    # Ej: "0#", "2251#A", "2241#A" → todos son códigos con #
    if re.search(r'<<WORD>>#', formato):
        return 'CODIGO#'
    
    # Paso 3: Normalizar EGEL-TESTIMONIO (número-palabras)
    # Ej: "1103-SATISFACTORIO", "992-AÚN NO SATISFACTORIO", "1159-SOBRESALIENTE"
    # Patrón: número-palabra(s)
    if re.match(r'^<<WORD>>-(<WORD>[\s\wÁÉÍÓÚÜÑ]*)+$', formato):
        return 'EGEL_RESULTADO'
    
    # Paso 4: Normalizar códigos de materia (individuales o listas)
    
    # Códigos de materia formato: <<WORD>>-<<WORD>>-<<WORD>> (3 partes)
    # Ej: "20007-48-0" o "20007-48-0 22092-1-0 22093-1-0"
    if re.search(r'<<WORD>>-<<WORD>>-<<WORD>>', formato):
        return 'MATERIA_CODIGO'
    
    # Códigos de materia formato: <<WORD>>-<<WORD>> (2 partes)
    # Ej: "123-2252" o "123-2252 9102-2252"
    if re.search(r'<<WORD>>-<<WORD>>', formato):
        return 'MATERIA_CODIGO'
    
    # Materias solo con números: <<WORD>> (pueden estar solas o en lista con espacios)
    # Ej: "8151", "123", "6886 9102"
    if re.search(r'^(<<WORD>>\s*)+$', formato):
        return 'MATERIA_CODIGO'
    
    # Códigos con letra: <WORD>-<<WORD>>-<WORD> (ej: CS-101-A)
    if re.search(r'<WORD>-<<WORD>>-<WORD>', formato):
        return 'MATERIA_CODIGO'
    
    # Patrón simple letra-número: <WORD>-<<WORD>>
    if re.search(r'<WORD>-<<WORD>>', formato):
        return 'MATERIA_CODIGO'
    
    # Paso 5: Normalizar STATUS ALUMNO
    # Puede ser: "A", "E", "B38", "B6A", "Activo123", etc.
    # Todos son códigos alfanuméricos cortos (palabras + números sin guiones)
    if re.match(r'^(<WORD>|<<WORD>>|<WORD><<WORD>>)+$', formato):
        return '<STATUS>'
    
    # Paso 6: Múltiples palabras con caracteres especiales en medio
    # Detectar patrones como: <WORD> <WORD>é<WORD> <WORD>í<WORD>
    # Esto indica nombres con acentos o caracteres especiales
    if re.search(r'(<WORD>[\s\w]*){3,}', formato):
        return '<NAME>'
    
    # Paso 7: Solo palabras separadas por espacios (al menos 2)
    if re.search(r'^(<WORD>\s+)+<WORD>$', formato):
        return '<NAME>'
    
    return formato

def detectar_formato(valor):
    """
    Detecta el patrón/formato de un valor
    
    Casos especiales:
    - Correos electrónicos: Se normalizan a <EMAIL>
    - Patrones repetitivos: Se normalizan para evitar diferencias por cantidad
    - Otros valores: Se aplican las transformaciones de número/palabra
    """
    if pd.isna(valor):
        return "<VACIO>"

    valor = str(valor).strip()
    
    # Si es un correo electrónico, retornar <EMAIL>
    if re.match(r'^[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[a-zA-Z0-9]+$', valor):
        return "<EMAIL>"
    
    # Para otros valores, aplicar transformaciones normales
    valor = re.sub(r"\d+", "<NUM>", valor)
    valor = re.sub(r"[A-Za-zÁÉÍÓÚÜÑ]+", "<WORD>", valor)
    
    # Normalizar patrones repetitivos
    valor = normalizar_patron_repetitivo(valor)
    
    return valor

def extraer_estructura(archivo):
    """
    Extrae la estructura de un archivo (columnas y formatos)
    
    Args:
        archivo: Ruta del archivo CSV o Excel
        
    Returns:
        Diccionario con la estructura del archivo
    """
    df = leer_archivo_universal(archivo)
    columnas = list(df.columns)
    
    # Extraer formatos de cada columna
    formatos = {}
    for col in columnas:
        formatos_col = set(df[col].dropna().astype(str).map(detectar_formato).unique())
        formatos[col] = list(formatos_col)  # Convertir a lista para JSON
    
    estructura = {
        "nombre_archivo": os.path.basename(archivo),  # Solo el nombre del archivo
        "columnas": columnas,
        "formatos": formatos,
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_columnas": len(columnas)
    }
    
    return estructura

def validar_limpieza_materias(archivo):
    """
    Valida que las columnas de materias NO tengan comas (formato limpiador)
    
    Args:
        archivo: Ruta del archivo a validar
        
    Returns:
        Tuple (bool, list): (es_valido, lista_de_problemas)
    """
    df = leer_archivo_universal(archivo)
    
    columnas_materias = [
        "MATERIAS INSCRITAS",
        "MATERIAS ACREDITADAS", 
        "MATERIAS REPROBADAS",
        "MATERIAS SEGUNDA INSCR",
        "MATERIAS TERCERA INSCR",
        "MATERIAS BAJAS VOLUNTARIAS"
    ]
    
    problemas = []
    
    for col in columnas_materias:
        if col in df.columns:
            # Contar celdas con comas
            celdas_con_comas = df[col].astype(str).str.contains(',', na=False).sum()
            
            if celdas_con_comas > 0:
                problemas.append({
                    'columna': col,
                    'celdas_con_comas': celdas_con_comas,
                    'total_celdas': len(df[col].dropna()),
                    'ejemplos': df[df[col].astype(str).str.contains(',', na=False)][col].head(3).tolist()
                })
    
    es_valido = len(problemas) == 0
    return es_valido, problemas

def comparar_con_estructura(archivo, estructura_base, max_ejemplos=3):
    """
    Compara un archivo contra una estructura base guardada
    
    Args:
        archivo: Ruta del archivo a comparar
        estructura_base: Diccionario con la estructura base (de extraer_estructura)
        max_ejemplos: Número máximo de ejemplos a mostrar
    """
    # Leer archivo a comparar
    df = leer_archivo_universal(archivo)
    cols_archivo = list(df.columns)
    cols_base = estructura_base["columnas"]
    formatos_base = estructura_base["formatos"]
    
    # Extraer nombre del archivo (compatible con rutas Unix y Windows)
    nombre_archivo = os.path.basename(archivo)
    
    print("=== Comparación contra archivo base ===")
    print(f"📋 Archivo base: {estructura_base['nombre_archivo']}")
    print(f"📅 Guardado el: {estructura_base['fecha']}")
    print(f"📊 Base tiene {len(cols_base)} columnas.")
    print(f"📊 {nombre_archivo} tiene {len(cols_archivo)} columnas.\n")
    
    # VALIDACIÓN DE LIMPIEZA (detecta comas en columnas de materias)
    print("=== 🧹 Validación de Limpieza de Datos ===")
    es_valido, problemas = validar_limpieza_materias(archivo)
    
    if es_valido:
        print("✅ ARCHIVO LIMPIO: Todas las columnas de materias están sin comas.")
    else:
        print("❌ ARCHIVO CON PROBLEMAS DE FORMATO: Se detectaron comas en columnas que deberían estar limpias.\n")
        print("⚠️ El limpiador de datos debería haber removido las comas de estas columnas:")
        for prob in problemas:
            print(f"\n   📍 Columna: '{prob['columna']}'")
            print(f"      ❌ {prob['celdas_con_comas']} celdas con comas de {prob['total_celdas']} totales")
            print(f"      📄 Ejemplos de valores con comas:")
            for ejemplo in prob['ejemplos']:
                print(f"         • {ejemplo}")
        print("\n   💡 Sugerencia: Ejecuta el limpiador de datos antes de continuar.\n")

    print("=== Comparación de columnas ===")
    if cols_archivo == cols_base:
        print("✅ Columnas iguales en el mismo orden.")
    else:
        if set(cols_archivo) == set(cols_base):
            print("⚠️ Columnas iguales pero en distinto orden.")
            print("   👉 Diferencias de orden encontradas:")
            for i, (c_archivo, c_base) in enumerate(zip(cols_archivo, cols_base)):
                if c_archivo != c_base:
                    print(f"      Posición {i+1}: Archivo -> '{c_archivo}' | Base -> '{c_base}'")
        else:
            faltan_en_archivo = set(cols_base) - set(cols_archivo)
            sobran_en_archivo = set(cols_archivo) - set(cols_base)
            if faltan_en_archivo:
                print(f"❌ Columnas de la base que faltan en el archivo: {faltan_en_archivo}")
            if sobran_en_archivo:
                print(f"⚠️ Columnas extra en el archivo: {sobran_en_archivo}")

    print("\n=== Comparación de formatos de llenado ===")
    for col in set(cols_archivo).intersection(cols_base):
        # Extraer formatos del archivo actual
        formatos_archivo = set(df[col].dropna().astype(str).map(detectar_formato).unique())
        formatos_base_col = set(formatos_base.get(col, []))

        if formatos_archivo == formatos_base_col:
            print(f"✅ Columna '{col}' tiene el mismo formato de llenado.")
        else:
            print(f"⚠️ Columna '{col}' tiene formatos diferentes.")
            diff_archivo = formatos_archivo - formatos_base_col
            diff_base = formatos_base_col - formatos_archivo
            if diff_archivo:
                print(f"   Formatos nuevos en archivo: {list(diff_archivo)[:max_ejemplos]}")
            if diff_base:
                print(f"   Formatos de la base no presentes: {list(diff_base)[:max_ejemplos]}")

    print("\n=== Resumen ===")
    print(f"Columnas en base: {cols_base}")
    print(f"Columnas en archivo: {cols_archivo}")


def comparar_csv(file1, file2, max_ejemplos=3):
    """
    Compara dos archivos CSV o Excel
    
    Args:
        file1: Ruta del primer archivo (CSV o Excel)
        file2: Ruta del segundo archivo (CSV o Excel)
        max_ejemplos: Número máximo de ejemplos a mostrar
    """
    # Leer archivos con soporte universal
    df1 = leer_archivo_universal(file1)
    df2 = leer_archivo_universal(file2)

    cols1 = list(df1.columns)
    cols2 = list(df2.columns)
    
    # Extraer nombres cortos de archivos
    nombre1 = os.path.basename(file1)
    nombre2 = os.path.basename(file2)
    
    print("="*70)
    print("COMPARACIÓN DE ARCHIVOS")
    print("="*70)
    print(f"📄 Archivo 1: {nombre1}")
    print(f"📄 Archivo 2: {nombre2}")
    print()
    
    # VALIDACIÓN DE LIMPIEZA PARA AMBOS ARCHIVOS
    print("🧹 VALIDACIÓN DE LIMPIEZA")
    print("-"*70)
    
    es_valido1, problemas1 = validar_limpieza_materias(file1)
    es_valido2, problemas2 = validar_limpieza_materias(file2)
    
    if es_valido1 and es_valido2:
        print("✅ Ambos archivos están limpios (sin comas en columnas de materias)")
    else:
        if not es_valido1:
            print(f"❌ {nombre1}: Detectadas comas en {len(problemas1)} columnas")
            for prob in problemas1:
                print(f"   • {prob['columna']}: {prob['celdas_con_comas']} celdas afectadas")
        else:
            print(f"✅ {nombre1}: Limpio")
            
        if not es_valido2:
            print(f"❌ {nombre2}: Detectadas comas en {len(problemas2)} columnas")
            for prob in problemas2:
                print(f"   • {prob['columna']}: {prob['celdas_con_comas']} celdas afectadas")
        else:
            print(f"✅ {nombre2}: Limpio")
    print()

    # COMPARACIÓN DE COLUMNAS
    print("📊 COMPARACIÓN DE COLUMNAS")
    print("-"*70)
    print(f"{nombre1}: {len(cols1)} columnas")
    print(f"{nombre2}: {len(cols2)} columnas")
    print()

    if cols1 == cols2:
        print("✅ Columnas idénticas en el mismo orden")
    else:
        if set(cols1) == set(cols2):
            print("⚠️ Mismas columnas pero en DIFERENTE ORDEN")
            diferencias = [(i+1, c1, c2) for i, (c1, c2) in enumerate(zip(cols1, cols2)) if c1 != c2]
            print(f"   Encontradas {len(diferencias)} posiciones diferentes:")
            for pos, c1, c2 in diferencias[:5]:  # Mostrar max 5
                print(f"   • Posición {pos}: '{c1}' ≠ '{c2}'")
            if len(diferencias) > 5:
                print(f"   ... y {len(diferencias)-5} más")
        else:
            faltan1 = set(cols2) - set(cols1)
            faltan2 = set(cols1) - set(cols2)
            
            if faltan2:
                print(f"❌ Faltan en {nombre2}:")
                for col in sorted(faltan2):
                    print(f"   • {col}")
            
            if faltan1:
                print(f"❌ Faltan en {nombre1}:")
                for col in sorted(faltan1):
                    print(f"   • {col}")
    print()

    # COMPARACIÓN DE FORMATOS
    print("📝 COMPARACIÓN DE FORMATOS")
    print("-"*70)
    
    columnas_comunes = set(cols1).intersection(cols2)
    formatos_diferentes = []
    formatos_iguales = 0
    
    for col in columnas_comunes:
        formatos1 = set(df1[col].dropna().astype(str).map(detectar_formato).unique())
        formatos2 = set(df2[col].dropna().astype(str).map(detectar_formato).unique())

        if formatos1 == formatos2:
            formatos_iguales += 1
        else:
            diff1 = formatos1 - formatos2
            diff2 = formatos2 - formatos1
            formatos_diferentes.append({
                'columna': col,
                'solo_archivo1': list(diff1)[:max_ejemplos],
                'solo_archivo2': list(diff2)[:max_ejemplos]
            })
    
    print(f"✅ {formatos_iguales} columnas con formato idéntico")
    
    if formatos_diferentes:
        print(f"⚠️ {len(formatos_diferentes)} columnas con formato DIFERENTE:")
        print()
        for item in formatos_diferentes:
            print(f"   📍 {item['columna']}")
            if item['solo_archivo1']:
                print(f"      Solo en {nombre1}: {item['solo_archivo1']}")
            if item['solo_archivo2']:
                print(f"      Solo en {nombre2}: {item['solo_archivo2']}")
            print()
    
    print("="*70)
    print("RESUMEN")
    print("="*70)
    
    # Contar problemas
    problemas_totales = 0
    if not es_valido1 or not es_valido2:
        problemas_totales += 1
    if cols1 != cols2:
        problemas_totales += 1
    if formatos_diferentes:
        problemas_totales += 1
    
    if problemas_totales == 0:
        print("✅ Archivos IDÉNTICOS en estructura y formato")
    else:
        print(f"⚠️ Se encontraron {problemas_totales} diferencias:")
        if not es_valido1 or not es_valido2:
            print("   • Problemas de limpieza (comas detectadas)")
        if cols1 != cols2:
            print("   • Diferencias en columnas")
        if formatos_diferentes:
            print(f"   • {len(formatos_diferentes)} columnas con formato diferente")
    print("="*70)