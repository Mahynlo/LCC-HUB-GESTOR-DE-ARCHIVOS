"""
Módulo para limpiar datos en archivos CSV/Excel
Limpia comas de columnas específicas relacionadas con materias
"""
import pandas as pd
import re


def limpiar_materias(ruta_archivo, ruta_salida, log_callback=None):
    """
    Limpia las comas de las columnas de materias
    
    Args:
        ruta_archivo: Ruta del archivo a limpiar
        ruta_salida: Ruta donde guardar el archivo limpio
        log_callback: Función para registrar mensajes de log
    
    Returns:
        str: Mensaje de éxito o error
    """
    try:
        # Importar utilidades de lectura
        from utils.file_reader import leer_archivo_universal, guardar_archivo_universal
        
        # Columnas a limpiar
        columnas_materias = [
            "MATERIAS INSCRITAS",
            "MATERIAS ACREDITADAS",
            "MATERIAS REPROBADAS",
            "MATERIAS SEGUNDA INSCR",
            "MATERIAS TERCERA INSCR",
            "MATERIAS BAJAS VOLUNTARIAS"
        ]
        
        # Columna de inglés con textos específicos a eliminar
        columna_ingles = "NIVEL/CICLO INGLES"
        textos_eliminar_ingles = [
            "de 4 ACREDITADO", 
            "de 4 PENDIENTE",
            "de 4 REQUISITO ACREDITADO PARA TITULACIÓN"
        ]
        textos_reemplazar_cero = ["NP", "INTRO"]
        
        if log_callback:
            log_callback("📂 Leyendo archivo...")
        
        # Leer el archivo
        df = leer_archivo_universal(ruta_archivo)
        
        if log_callback:
            log_callback(f"✅ Archivo leído: {len(df)} filas, {len(df.columns)} columnas")
        
        # Contador de cambios
        cambios_totales = 0
        columnas_procesadas = []
        
        # Procesar cada columna de materias
        for columna in columnas_materias:
            if columna in df.columns:
                if log_callback:
                    log_callback(f"🔄 Procesando columna: {columna}")
                
                # Contar valores con comas antes de limpiar
                valores_con_comas = df[columna].astype(str).str.contains(',', na=False).sum()
                
                if valores_con_comas > 0:
                    # Función para limpiar cada celda
                    def limpiar_celda(valor):
                        # Si es NaN o vacío, devolver string vacío (no NaN)
                        if pd.isna(valor):
                            return ''
                        
                        # Convertir a string
                        valor_str = str(valor).strip()
                        
                        # Si es 'nan' o vacío, devolver string vacío
                        if valor_str == '' or valor_str.lower() == 'nan':
                            return ''
                        
                        # Limpiar comas: reemplazar comas (con o sin espacios) por un solo espacio
                        return re.sub(r'\s*,\s*', ' ', valor_str)
                    
                    # Aplicar limpieza y convertir NaN a string vacío
                    df[columna] = df[columna].apply(limpiar_celda)
                    # Asegurar que no haya NaN en la columna
                    df[columna] = df[columna].fillna('')
                    
                    cambios_totales += valores_con_comas
                    columnas_procesadas.append(columna)
                    
                    if log_callback:
                        log_callback(f"   ✓ {valores_con_comas} celdas limpiadas")
                else:
                    if log_callback:
                        log_callback(f"   ℹ️ No se encontraron comas")
            else:
                if log_callback:
                    log_callback(f"   ⚠️ Columna '{columna}' no encontrada")
        
        # Procesar columna de inglés (eliminar textos específicos)
        if columna_ingles in df.columns:
            if log_callback:
                log_callback(f"🔄 Procesando columna: {columna_ingles}")
            
            # Función para limpiar la columna de inglés
            def limpiar_ingles(valor):
                if pd.isna(valor):
                    return ''
                
                valor_str = str(valor).strip()
                
                if valor_str == '' or valor_str.lower() == 'nan':
                    return ''
                
                # PRIMERO: Eliminar los textos específicos
                for texto in textos_eliminar_ingles:
                    valor_str = valor_str.replace(texto, '').strip()
                
                # SEGUNDO: Después de limpiar, verificar si quedó NP o INTRO
                valor_upper = valor_str.upper().strip()
                
                if valor_upper == 'NP' or valor_upper == 'INTRO':
                    return '0'
                
                return valor_str
            
            # Contar cambios antes de aplicar
            valores_antes = df[columna_ingles].copy()
            
            # Aplicar limpieza
            df[columna_ingles] = df[columna_ingles].apply(limpiar_ingles)
            df[columna_ingles] = df[columna_ingles].fillna('')
            
            # Contar valores que cambiaron
            valores_modificados = (valores_antes.astype(str) != df[columna_ingles].astype(str)).sum()
            
            if valores_modificados > 0:
                cambios_totales += valores_modificados
                columnas_procesadas.append(columna_ingles)
                
                if log_callback:
                    log_callback(f"   ✓ {valores_modificados} celdas limpiadas (textos eliminados/reemplazados)")
            else:
                if log_callback:
                    log_callback(f"   ℹ️ No se encontraron cambios necesarios")
        else:
            if log_callback:
                log_callback(f"   ⚠️ Columna '{columna_ingles}' no encontrada")
        
        if cambios_totales == 0:
            mensaje = "ℹ️ No se encontraron comas para limpiar en ninguna columna"
            if log_callback:
                log_callback(mensaje)
            return mensaje
        
        # Reemplazar TODOS los NaN del DataFrame con string vacío antes de guardar
        # Esto asegura que no aparezca 'nan' en ninguna celda del archivo generado
        df = df.fillna('')
        
        # Guardar archivo limpio
        if log_callback:
            log_callback(f"💾 Guardando archivo limpio en: {ruta_salida}")
        
        # Guardar sin mostrar 'nan' en celdas vacías
        if ruta_salida.endswith('.csv'):
            # utf-8-sig incluye BOM para que Excel en Windows reconozca los acentos correctamente
            df.to_csv(ruta_salida, index=False, na_rep='', encoding='utf-8-sig')
        elif ruta_salida.endswith(('.xlsx', '.xlsm')):
            if ruta_salida.endswith('.xlsm'):
                # xlsm no se puede crear, convertir a xlsx
                ruta_salida = ruta_salida.replace('.xlsm', '.xlsx')
                if log_callback:
                    log_callback("⚠️ Nota: .xlsm convertido a .xlsx (Excel sin macros)")
            df.to_excel(ruta_salida, index=False, engine='openpyxl')
        else:
            # Formato desconocido, usar función universal
            guardar_archivo_universal(df, ruta_salida)
        
        mensaje_final = (
            f"✅ Limpieza completada exitosamente\n\n"
            f"📊 Resumen:\n"
            f"   • Total de celdas limpiadas: {cambios_totales}\n"
            f"   • Columnas procesadas: {len(columnas_procesadas)}\n"
            f"   • Archivo guardado: {ruta_salida}"
        )
        
        if log_callback:
            log_callback("=" * 50)
            log_callback(mensaje_final)
        
        return mensaje_final
        
    except FileNotFoundError:
        error = f"❌ Error: No se encontró el archivo {ruta_archivo}"
        if log_callback:
            log_callback(error)
        return error
    except Exception as e:
        error = f"❌ Error al limpiar datos: {str(e)}"
        if log_callback:
            log_callback(error)
        return error
