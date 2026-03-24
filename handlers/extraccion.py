"""
Handlers para las operaciones de extracción de datos
"""
import io
import os
from contextlib import redirect_stdout
import flet as ft
from flet_core import colors, icons
from utils.paths import get_relative_output_path
from utils.notificaciones import mostrar_notificacion, mostrar_notificacion_con_detalles

def crear_handler_extraer_columnas(
    ruta_archivo_actual,
    columnas_extraer,
    nombre_archivo_extractor,
    formato_archivo_extractor,
    ruta_guardado_extractor,
    resultado_extractor,
    log_extractor,
    page,
    extraer_columnas_func
):
    """Crea el handler para extraer columnas"""
    def btn_extraer_columnas_click(e):
        if not ruta_archivo_actual["path"] or not columnas_extraer.value:
            resultado_extractor.value = "❌ Selecciona archivo y columnas"
            resultado_extractor.color = colors.RED
            page.update()
            return
        
        resultado_extractor.value = "⏳ Extrayendo columnas..."
        resultado_extractor.color = colors.ORANGE
        page.update()
        
        try:
            cols = [col.strip() for col in columnas_extraer.value.split(',') if col.strip()]
            
            # Construir nombre completo del archivo
            nombre = nombre_archivo_extractor.value if nombre_archivo_extractor.value else "columnas_extraidas"
            formato = formato_archivo_extractor.value if formato_archivo_extractor.value else "csv"
            ruta = ruta_guardado_extractor.value if ruta_guardado_extractor.value else "output/"
            
            # Convertir ruta relativa a absoluta
            ruta_absoluta = get_relative_output_path(ruta)
            
            # Construir ruta completa del archivo
            archivo_completo = f"{ruta_absoluta}{os.sep}{nombre}.{formato}"
            
            output = io.StringIO()
            with redirect_stdout(output):
                extraer_columnas_func(ruta_archivo_actual["path"], cols, archivo_completo)
            
            log_extractor.value = output.getvalue()
            resultado_extractor.value = f"✅ Columnas extraídas: {archivo_completo}"
            resultado_extractor.color = colors.GREEN
            
            # Notificación de éxito
            mostrar_notificacion_con_detalles(
                page,
                "Columnas extraídas exitosamente",
                f"Se guardó en: {archivo_completo}",
                tipo="success"
            )
        except Exception as ex:
            resultado_extractor.value = f"❌ Error al extraer columnas"
            resultado_extractor.color = colors.RED
            log_extractor.value = f"Error: {str(ex)}"
        
        page.update()
    
    return btn_extraer_columnas_click

def crear_handler_extraer_filas(
    ruta_archivo_actual,
    expedientes_buscar,
    nombres_buscar,
    nombre_archivo_extractor,
    formato_archivo_extractor,
    ruta_guardado_extractor,
    resultado_extractor,
    log_extractor,
    page,
    extraer_filas_func
):
    """Crea el handler para extraer filas"""
    def btn_extraer_filas_click(e):
        if not ruta_archivo_actual["path"]:
            resultado_extractor.value = "❌ Selecciona un archivo"
            resultado_extractor.color = colors.RED
            page.update()
            return
        
        if not expedientes_buscar.value and not nombres_buscar.value:
            resultado_extractor.value = "❌ Ingresa al menos un expediente o nombre"
            resultado_extractor.color = colors.RED
            page.update()
            return
        
        resultado_extractor.value = "⏳ Extrayendo filas..."
        resultado_extractor.color = colors.ORANGE
        page.update()
        
        try:
            expedientes = [exp.strip() for exp in expedientes_buscar.value.split(',') if exp.strip()] if expedientes_buscar.value else None
            nombres = [nom.strip() for nom in nombres_buscar.value.split(',') if nom.strip()] if nombres_buscar.value else None
            
            # Construir nombre completo del archivo
            nombre = nombre_archivo_extractor.value if nombre_archivo_extractor.value else "filas_extraidas"
            formato = formato_archivo_extractor.value if formato_archivo_extractor.value else "csv"
            ruta = ruta_guardado_extractor.value if ruta_guardado_extractor.value else "output/"
            
            # Convertir ruta relativa a absoluta
            ruta_absoluta = get_relative_output_path(ruta)
            
            # Construir ruta completa del archivo
            archivo_completo = f"{ruta_absoluta}{os.sep}{nombre}.{formato}"
            
            output = io.StringIO()
            with redirect_stdout(output):
                extraer_filas_func(ruta_archivo_actual["path"], expedientes, nombres, archivo_completo)
            
            log_extractor.value = output.getvalue()
            resultado_extractor.value = f"✅ Filas extraídas: {archivo_completo}"
            resultado_extractor.color = colors.GREEN
            
            # Notificación de éxito
            mostrar_notificacion_con_detalles(
                page,
                "Filas extraídas exitosamente",
                f"Se guardó en: {archivo_completo}",
                tipo="success"
            )
        except Exception as ex:
            resultado_extractor.value = f"❌ Error al extraer filas"
            resultado_extractor.color = colors.RED
            log_extractor.value = f"Error: {str(ex)}"
        
        page.update()
    
    return btn_extraer_filas_click

def crear_handler_extraer_combinado(
    ruta_archivo_actual,
    columnas_extraer_combo,
    criterios_busqueda_combo,
    nombre_archivo_combo,
    formato_archivo_combo,
    ruta_guardado_combo,
    resultado_extractor,
    log_extractor,
    page,
    leer_archivo_universal_func,
    guardar_archivo_universal_func,
    guardar_columnas_func,
    guardar_criterios_func
):
    """
    Crea el handler para extracción combinada
    
    Args:
        nombre_archivo_combo: Campo con el nombre del archivo (sin extensión)
        formato_archivo_combo: Dropdown con el formato (csv, xlsx, xlsm)
        ruta_guardado_combo: Campo con la ruta donde guardar
        leer_archivo_universal_func: Función para leer CSV o Excel
        guardar_archivo_universal_func: Función para guardar CSV o Excel
        guardar_columnas_func: Función para guardar columnas en storage
        guardar_criterios_func: Función para guardar criterios en storage
    """
    def btn_extraer_combinado_click(e):
        if not ruta_archivo_actual["path"]:
            resultado_extractor.value = "❌ Selecciona un archivo"
            resultado_extractor.color = colors.RED
            page.update()
            return
        
        tiene_columnas = columnas_extraer_combo.value and columnas_extraer_combo.value.strip()
        tiene_criterios = criterios_busqueda_combo.value and criterios_busqueda_combo.value.strip()
        
        # Guardar valores para la próxima vez
        if tiene_columnas:
            guardar_columnas_func(page, columnas_extraer_combo.value)
        if tiene_criterios:
            guardar_criterios_func(page, criterios_busqueda_combo.value)
        
        if not tiene_columnas and not tiene_criterios:
            resultado_extractor.value = "❌ Ingresa columnas y/o criterios de búsqueda"
            resultado_extractor.color = colors.RED
            page.update()
            return
        
        resultado_extractor.value = "⏳ Procesando extracción combinada..."
        resultado_extractor.color = colors.ORANGE
        page.update()
        
        try:
            output = io.StringIO()
            
            with redirect_stdout(output):
                print("=== EXTRACCIÓN COMBINADA ===\n")
                
                import pandas as pd
                df = leer_archivo_universal_func(ruta_archivo_actual["path"])
                print(f"📊 Archivo original: {len(df)} filas, {len(df.columns)} columnas\n")
                
                if tiene_criterios:
                    print("--- PASO 1: Filtrando filas ---")
                    filtro = pd.Series([False] * len(df))
                    
                    lineas = criterios_busqueda_combo.value.strip().split('\n')
                    criterios_procesados = []
                    
                    for i, linea in enumerate(lineas, 1):
                        linea = linea.strip()
                        if not linea:
                            continue
                            
                        if '|' in linea:
                            # Formato con separador: EXPEDIENTE | NOMBRE
                            partes = linea.split('|', 1)
                            expediente = partes[0].strip()
                            nombre = partes[1].strip() if len(partes) > 1 else ""
                            criterios_procesados.append({
                                'expediente': expediente,
                                'nombre': nombre,
                                'linea_original': linea
                            })
                        else:
                            # Formato sin separador: solo EXPEDIENTE
                            # Aceptar cualquier texto como expediente (puede tener números, letras, guiones, etc.)
                            criterios_procesados.append({
                                'expediente': linea,
                                'nombre': '',
                                'linea_original': linea
                            })
                    
                    print(f"📝 Criterios procesados: {len(criterios_procesados)}")
                    print(f"ℹ️  Nota: La búsqueda se realiza SOLO por EXPEDIENTE, el nombre es informativo\n")
                    
                    # Contador de expedientes no encontrados
                    expedientes_no_encontrados = []
                    
                    for criterio in criterios_procesados:
                        # BÚSQUEDA SOLO POR EXPEDIENTE (el nombre es solo referencia)
                        if criterio['expediente'] and 'EXPEDIENTE' in df.columns:
                            filtro_exp = df['EXPEDIENTE'].astype(str).str.strip() == criterio['expediente']
                            coincidencias = filtro_exp.sum()
                            
                            # Obtener el nombre REAL de la base de datos para mostrar en logs
                            if coincidencias > 0 and 'NOMBRE' in df.columns:
                                nombre_real = df[filtro_exp]['NOMBRE'].iloc[0]
                                print(f"   ✅ Expediente {criterio['expediente']} → {nombre_real}: {coincidencias} coincidencia(s)")
                            elif coincidencias > 0:
                                # Encontrado pero sin columna NOMBRE
                                print(f"   ✅ Expediente {criterio['expediente']}: {coincidencias} coincidencia(s)")
                            else:
                                # NO encontrado
                                nombre_ref = f" ({criterio['nombre']})" if criterio['nombre'] else ""
                                print(f"   ❌ Expediente {criterio['expediente']}{nombre_ref}: NO ENCONTRADO")
                                expedientes_no_encontrados.append(criterio['expediente'])
                            
                            filtro = filtro | filtro_exp
                        else:
                            print(f"   ⚠️ Expediente {criterio['expediente']}: Columna EXPEDIENTE no encontrada")
                    
                    df = df[filtro]
                    print(f"\n✅ Expedientes encontrados: {len(df)} de {len(criterios_procesados)}")
                    if expedientes_no_encontrados:
                        print(f"❌ Expedientes NO encontrados: {len(expedientes_no_encontrados)}")
                        print(f"   → {', '.join(expedientes_no_encontrados)}")
                    
                    # Mostrar tabla con los datos filtrados
                    if len(df) > 0:
                        from tabulate import tabulate
                        # Seleccionar columnas clave para mostrar en la tabla
                        columnas_mostrar = []
                        if 'EXPEDIENTE' in df.columns:
                            columnas_mostrar.append('EXPEDIENTE')
                        if 'NOMBRE' in df.columns:
                            columnas_mostrar.append('NOMBRE')
                        if 'CORREO' in df.columns:
                            columnas_mostrar.append('CORREO')
                        
                        if columnas_mostrar:
                            print(f"\n📋 Datos encontrados:")
                            # Mostrar hasta 10 filas en la tabla
                            print(tabulate(df[columnas_mostrar].head(10), headers='keys', tablefmt='simple', showindex=False))
                            if len(df) > 10:
                                print(f"\n   ... y {len(df) - 10} fila(s) más")
                    print()
                
                if tiene_columnas:
                    print("--- PASO 2: Seleccionando columnas ---")
                    cols = [col.strip() for col in columnas_extraer_combo.value.split(',') if col.strip()]
                    cols_encontradas = [c for c in cols if c in df.columns]
                    cols_no_encontradas = [c for c in cols if c not in df.columns]
                    
                    if cols_no_encontradas:
                        print(f"⚠️ Columnas NO encontradas: {cols_no_encontradas}")
                    
                    if cols_encontradas:
                        df = df[cols_encontradas]
                        print(f"✅ Columnas seleccionadas: {cols_encontradas}")
                    else:
                        print("❌ Ninguna columna especificada existe en el archivo")
                
                if len(df) > 0:
                    # Construir nombre completo del archivo
                    nombre = nombre_archivo_combo.value if nombre_archivo_combo.value else "datos_filtrados"
                    formato = formato_archivo_combo.value if formato_archivo_combo.value else "csv"
                    ruta = ruta_guardado_combo.value if ruta_guardado_combo.value else "output/"
                    
                    # Convertir ruta relativa a absoluta
                    ruta_absoluta = get_relative_output_path(ruta)
                    
                    # Construir ruta completa del archivo
                    archivo_completo = f"{ruta_absoluta}{os.sep}{nombre}.{formato}"
                    
                    guardar_archivo_universal_func(df, archivo_completo)
                    print(f"\n📊 Resultado final: {len(df)} filas, {len(df.columns)} columnas")
                    print(f"💾 Guardado en: {archivo_completo}\n")
                else:
                    print("\n⚠️ No hay datos para guardar después del filtrado")
            
            log_extractor.value = output.getvalue()
            
            if len(df) > 0:
                resultado_extractor.value = f"✅ Extracción combinada exitosa: {archivo_completo}"
                resultado_extractor.color = colors.GREEN
                
                # Notificación de éxito
                mostrar_notificacion_con_detalles(
                    page,
                    "Extracción combinada exitosa",
                    [f"{len(df)} filas extraídas", f"Guardado en: {archivo_completo}"],
                    tipo="success"
                )
            else:
                resultado_extractor.value = "⚠️ No se encontraron datos con los criterios especificados"
                resultado_extractor.color = colors.ORANGE
                
                # Notificación de advertencia
                mostrar_notificacion(
                    page,
                    "No se encontraron datos con los criterios especificados",
                    tipo="warning"
                )
                
        except Exception as ex:
            resultado_extractor.value = f"❌ Error en extracción combinada"
            resultado_extractor.color = colors.RED
            log_extractor.value = f"Error: {str(ex)}\n\n" + output.getvalue()
        
        page.update()
    
    return btn_extraer_combinado_click
