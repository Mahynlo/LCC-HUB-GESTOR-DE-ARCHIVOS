# 📋 Herramienta: Ordenar Columnas

La herramienta **Ordenar** reordena las columnas de tu archivo para que coincidan con el formato estándar de LCC Hub.

## 📋 ¿Qué hace?

Reorganiza las columnas de tu archivo:
- 📊 Ordena según formato estándar LCC Hub
- ✅ Mantiene todas las columnas originales
- 🔄 Agrega columnas faltantes (vacías si es necesario)
- 💾 Genera nuevo archivo con columnas ordenadas

---

## 🎯 ¿Por qué Ordenar?

### Problema: Columnas Desordenadas
Tu archivo puede tener:
```
CORREO | EXPEDIENTE | TELEFONO | NOMBRE | ...
```

### Solución: Orden Estándar
Después de ordenar:
```
EXPEDIENTE | NOMBRE | CORREO | TELEFONO | ...
```

**Beneficios:**
- ✅ Compatibilidad con otros sistemas
- 📊 Fácil lectura y validación
- 🔧 Consistencia en todos los archivos
- 🚀 Procesamiento más rápido

---

## 🎯 Cómo Usar

### Pasos:

1. **Selecciona un archivo** (columna izquierda)
   - CSV, Excel o XLSM

2. **Configura la salida**:
   - **Nombre**: `archivo_ordenado` (sin extensión)
   - **Formato**: CSV o Excel
   - **Ruta**: `output/` o personalizada

3. **Presiona "Ordenar Columnas"**

4. **Revisa los logs** para ver:
   - Orden antes/después
   - Columnas movidas
   - Resultado final

---

## 📈 Formato Estándar LCC Hub

El orden estándar de columnas es:

```
1.  EXPEDIENTE
2.  NOMBRE
3.  CORREO
4.  TELEFONO
5.  CARRERA
6.  SEMESTRE
7.  PROMEDIO
8.  MATERIAS_CURSADAS
9.  CREDITOS
10. FECHA_INGRESO
... (continúa según formato oficial)
```

> 💡 **Nota**: El formato exacto está definido en `data/Formato_LCCHub.csv`

---

## ⚠️ Consideraciones Importantes

### ✅ Lo que SÍ hace:
- Reordena columnas según estándar
- Mantiene todos los datos intactos
- Preserva tipos de datos
- Funciona con CSV y Excel

### ❌ Lo que NO hace:
- No modifica el contenido de las celdas
- No agrega datos faltantes (solo columnas vacías)
- No valida el formato de los datos
- No elimina columnas adicionales

---

## 💡 Mejores Prácticas

1. ✅ **Ordena antes de procesar**: Facilita operaciones subsecuentes
2. 📊 **Valida después**: Usa "Comparar" para confirmar
3. 🔄 **Guarda original**: Mantén backup del archivo sin ordenar
4. 📋 **Documenta cambios**: Registra qué archivos fueron ordenados
5. 🧪 **Prueba primero**: Ordena archivo pequeño de prueba
