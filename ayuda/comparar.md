# 🔍 Herramienta: Comparar Archivos

La herramienta **Comparar** permite verificar que tus archivos cumplan con el formato estándar de LCC Hub.

## 📋 ¿Qué hace?

Compara la estructura de tu archivo con un formato de referencia y detecta:
- ✅ Columnas que coinciden
- ❌ Columnas faltantes
- ⚠️ Columnas adicionales (no requeridas)
- 🔍 Diferencias en el orden de las columnas

---

## 🎯 Modos de Comparación

### 1️⃣ Comparar con Formato por Defecto
Usa el formato estándar **`Formato_LCCHub.csv`** incluido en la aplicación.

**Pasos:**
1. Carga un archivo desde la columna izquierda
2. Presiona **"Usar Formato_LCCHub.csv"**
3. Presiona **"Comparar con Formato Cargado"**

### 2️⃣ Comparar con Formato Personalizado
Usa tu propio archivo como referencia.

**Pasos:**
1. Carga un archivo a comparar (columna izquierda)
2. Presiona **"Cargar Otro Formato"**
3. Selecciona tu archivo de referencia
4. Presiona **"Comparar con Formato Cargado"**

### 3️⃣ Comparar Dos Archivos Directamente
Compara dos archivos CSV/Excel entre sí.

**Pasos:**
1. Carga el primer archivo (columna izquierda)
2. Presiona **"Seleccionar Archivo de Referencia"**
3. Selecciona el segundo archivo
4. Presiona **"Comparar con Referencia"**

---


## 🔧 Casos de Uso

### 📝 Caso 1: Validar Archivo Antes de Procesar
**Problema:** Tienes un archivo nuevo y quieres verificar si es compatible.

**Solución:**
1. Compara con `Formato_LCCHub.csv`
2. Revisa las columnas faltantes
3. Agrega las columnas requeridas a tu archivo
4. Vuelve a comparar para confirmar

### 🔄 Caso 2: Verificar Archivo Procesado
**Problema:** Ordenaste un archivo y quieres confirmar que quedó correcto.

**Solución:**
1. Compara el archivo ordenado con el formato estándar
2. Verifica que todas las columnas estén presentes
3. Confirma el orden de columnas

### 📊 Caso 3: Comparar Archivos de Diferentes Periodos
**Problema:** Quieres ver si dos archivos de diferentes fechas tienen la misma estructura.

**Solución:**
1. Usa "Comparar con Referencia"
2. Selecciona archivo antiguo como referencia
3. Compara con archivo nuevo
4. Detecta cambios en la estructura

---

## ⚠️ Notas Importantes

- 🔍 La comparación es **case-sensitive** (distingue mayúsculas/minúsculas)
- 📝 Solo compara **nombres de columnas**, no el contenido
- ✅ Un archivo puede tener **columnas adicionales** y aún ser válido
- ⚠️ Las **columnas faltantes** pueden causar problemas en otros procesos

---

## 💡 Consejos

1. ✅ **Siempre compara antes de procesar**: Evita errores
2. 📋 **Guarda formatos de referencia**: Mantén plantillas actualizadas
3. 🔄 **Compara después de ordenar**: Verifica que el proceso fue exitoso
4. 📊 **Documenta diferencias**: Anota cambios en formatos oficiales
