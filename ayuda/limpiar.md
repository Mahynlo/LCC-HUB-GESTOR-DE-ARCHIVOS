# 🧹 Herramienta: Limpiar Datos

La herramienta **Limpiar** normaliza y limpia los datos de materias en archivos de alumnos, eliminando códigos repetidos y formateando correctamente.

## 📋 ¿Qué hace?

Esta herramienta procesa columnas de materias y:
- 🔍 Detecta códigos de materia repetidos
- ✂️ Elimina duplicados manteniendo solo la primera aparición
- 🔧 Normaliza formato de códigos
- ✅ Valida estructura de datos

---

## 🎯 Cómo Usar

### Pasos:

1. **Selecciona un archivo** (columna izquierda)
   - Debe contener columnas de materias

2. **Configura la salida**:
   - **Nombre**: `archivo_limpio` (sin extensión)
   - **Formato**: CSV o Excel
   - **Ruta**: `output/` o personalizada

3. **Presiona "Limpiar Datos"**

4. **Revisa los logs** para ver:
   - Columnas procesadas
   - Datos antes/después
   - Problemas detectados

---

## 📊 Proceso de Limpieza

La herramienta realiza los siguientes pasos:

### 1️⃣ Detección de Columnas
```
🔍 Buscando columnas de materias...
✅ Columnas detectadas: MATERIAS, MATERIAS_CURSADAS
```

### 2️⃣ Análisis de Datos
```
📊 Analizando: MATERIAS
   Antes: MAT101|MAT102|MAT101|MAT103
   Duplicados encontrados: MAT101 (aparece 2 veces)
```

### 3️⃣ Limpieza
```
🧹 Limpiando duplicados...
✅ Limpieza completada
   Después: MAT101|MAT102|MAT103
```

### 4️⃣ Guardado
```
💾 Guardando archivo limpio...
✅ Archivo guardado: output/archivo_limpio.csv
```

---

## ⚠️ Consideraciones Importantes

### ✅ Lo que SÍ hace:
- Elimina códigos de materia duplicados
- Preserva el orden (mantiene primera aparición)
- Procesa todas las columnas de materias
- Mantiene intactas las demás columnas

### ❌ Lo que NO hace:
- No valida si los códigos de materia son correctos
- No ordena alfabéticamente los códigos
- No combina materias de diferentes columnas
- No modifica el contenido de otras columnas

---

## 💡 Mejores Prácticas

1. ✅ **Haz backup primero**: Guarda el archivo original
2. 📊 **Revisa los logs**: Verifica qué se corrigió
3. 🔍 **Valida después**: Abre el archivo y revisa muestras
4. 🧪 **Prueba con subset**: Limpia primero 10-20 filas de prueba
5. 📋 **Documenta cambios**: Anota qué archivos fueron limpiados
