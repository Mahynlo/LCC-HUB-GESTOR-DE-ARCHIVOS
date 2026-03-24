import pandas as pd
from utils.file_reader import leer_archivo_universal, guardar_archivo_universal

# Definir columnas de referencia según tu mapeo (usando los nombres comentados)
COLUMNAS_REFERENCIA = [
    "NOMBRE PROGRAMA",                     # programName
    "CLAVE PROGRAMA",                      # programKey
    "PLAN",                                # studyPlan
    "EXPEDIENTE",                          # studentID
    "NOMBRE",                              # name
    "STATUS ALUMNO",                       # studentStatus
    "CRED.PASANTE",                        # requiredCredits
    "CRED.APROB.",                         # approvedCredits
    "PROM.KDXS",                           # kardexGrade
    "PROM.PERIODO",                        # periodGrade
    "MAT.APROB.",                          # approvedSubjects
    "MAT.REP.",                            # repSubjects
    "MATERIAS REPROBADAS",                 # failedSubjects
    "MATERIAS ACREDITADAS",                # creditedSubjects
    "MATERIAS INSCRITAS",                  # enrolledSubjects
    "MATERIAS SEGUNDA INSCR",              # secondEnrolledSubjects
    "MATERIAS TERCERA INSCR",              # thirdEnrolledSubjects
    "MATERIAS BAJAS VOLUNTARIAS",          # droppedSubjects
    "CRED.INSC.",                          # enrolledCredits
    "NIVEL/CICLO INGLES",                  # levelAndCycleEnglish
    "CORREO",                              # email
    "CRED CULT",                           # cultCredits
    "CRED DEP",                            # sportsCredits
    "PRACTICA PROFESIONAL ESTATUS Y CICLO",# internshipStatus
    "SERVICIOSOCIALMATERIAESTATUS-CICLO",  # socialServiceStatus
    "EGEL-TESTIMONIO"                      # egelTestimony
]

def ordenar_columnas(archivo_a_ordenar, salida):
    """
    Ordena las columnas de un archivo CSV o Excel según el estándar LCC HUB
    
    Args:
        archivo_a_ordenar: Ruta del archivo a ordenar (CSV o Excel)
        salida: Ruta donde guardar el resultado
    """
    # Leer archivo (soporta CSV y Excel)
    df = leer_archivo_universal(archivo_a_ordenar)

    columnas_orig = list(df.columns)

    print("\n=== Comparación de columnas ===")
    print(f"📊 El archivo tiene {len(columnas_orig)} columnas.")
    print(f"📊 La referencia tiene {len(COLUMNAS_REFERENCIA)} columnas.\n")

    # Verificar columnas faltantes y extras
    faltantes = set(COLUMNAS_REFERENCIA) - set(columnas_orig)
    extras = set(columnas_orig) - set(COLUMNAS_REFERENCIA)

    if faltantes:
        print(f"⚠️ Columnas que faltan en el archivo: {faltantes}")

    if extras:
        print(f"⚠️ Columnas extra en el archivo: {extras}")

    if not faltantes and not extras:
        print("✅ El archivo tiene exactamente las columnas esperadas.")

    # Reordenar solo con las que estén en ambos
    columnas_comunes = [c for c in COLUMNAS_REFERENCIA if c in df.columns]
    df_reordenado = df[columnas_comunes]

    # Guardar salida (detecta automáticamente el formato por extensión)
    guardar_archivo_universal(df_reordenado, salida)
    print(f"✅ Archivo guardado con columnas ordenadas en: {salida}\n")

    # Diferencias de orden
    print("=== Diferencias de orden de columnas ===")
    for i, col in enumerate(COLUMNAS_REFERENCIA):
        if i < len(columnas_orig) and columnas_orig[i] != col:
            print(f"👉 Posición {i+1}: referencia -> '{col}' | archivo -> '{columnas_orig[i]}'")