# 📂 Cargar Datos Oficiales

Esta sección permite **importar archivos oficiales** con datos de alumnos a la base de datos interna de la aplicación.

## 📋 ¿Para qué sirve?

- Cargar información de alumnos desde archivos CSV o Excel.
- Actualizar datos de alumnos existentes.
- Restaurar backups con información de autorizaciones.
- Mantener la base de datos sincronizada con información oficial.

---

## 📁 Formatos de Archivo Soportados

### Archivos Compatibles
- **CSV** (.csv): Separado por comas, con codificación UTF-8
- **Excel** (.xlsx, .xls): Formato Microsoft Excel

### Estructura Requerida

El archivo **debe contener al menos** estas columnas:

#### Columnas Obligatorias:
1. **Expediente** (o "No. Expediente", "Exp", "ID")
   - Número de expediente único del alumno
   - Ejemplo: `202312345`, `A01234567`

2. **Nombre** (o "Nombre Completo", "Alumno", "Estudiante")
   - Nombre completo del alumno
   - Ejemplo: `Juan Pérez García`

| Expediente      |      Nombre     | 
|:--------------- |:---------------:|
| No.expediente   | Nombre alumno   |

#### Columna Opcional (para Backups):
3. **Autorizado** (o "Autorización", "Autorizado", "Firma")
   - Indica si el alumno autorizó el uso de datos
   - Valores: `Sí`, `No`, `Si`, `Yes`, `True`, `False`, `1`, `0`

| Expediente | Nombre      | Autorizado |
|:---------- |:-----------:| ----------:|
| 12345678   | Juan Perez  | Sí         |
| 87654321   | Juan garcia | No         |

---

## 🎯 Cómo Cargar Archivos

### Método 1: Arrastrar y Soltar (Drag & Drop)
1. Arrastra el archivo desde tu explorador de archivos
2. Suéltalo sobre el área de carga (recuadro azul)
3. La aplicación procesará el archivo automáticamente

### Método 2: Seleccionar Archivo
1. Haz clic en el **área de carga** (recuadro azul)
2. Se abrirá un selector de archivos
3. Busca y selecciona tu archivo CSV o Excel
4. Haz clic en **"Abrir"**

---

## 📊 Proceso de Carga

Cuando cargas un archivo, la aplicación:

1. **📖 Lee el archivo**: Detecta el formato y lo parsea
2. **🔍 Detecta columnas**: Identifica automáticamente las columnas de Expediente, Nombre y Autorizado
3. **✅ Valida datos**: Verifica que los datos sean válidos
4. **💾 Guarda en BD**: Inserta o actualiza los registros
5. **📈 Muestra resumen**: Te indica cuántos alumnos se agregaron/actualizaron

---

## 🔄 Tipos de Carga

### Carga Normal (Sin columna "Autorizado")
```
Expediente | Nombre
-----------|------------------
202312345  | Juan Pérez García
202312346  | María López Díaz
```

**Resultado:**
- Alumnos nuevos se agregan a la BD
- Alumnos existentes actualizan su nombre
- Estado de autorización no se modifica

### Carga de Backup (Con columna "Autorizado")
```
Expediente | Nombre            | Autorizado
-----------|-------------------|------------
202312345  | Juan Pérez García | Sí
202312346  | María López Díaz  | No
```

**Resultado:**
- Alumnos nuevos se agregan con su estado de autorización
- Alumnos existentes actualizan nombre Y estado de autorización
- **Útil para restaurar backups**

---

## 📝 Logs de Proceso

Durante la carga verás información detallada:

```
📂 Procesando archivo: alumnos_2024.csv
✅ Archivo CSV leído correctamente
📊 Total de filas en el archivo: 150
📋 Columna de expediente detectada: 'EXPEDIENTE'
📋 Columna de nombre detectada: 'NOMBRE'
✅ Filas válidas: 148
⚠️ Filas omitidas (datos incompletos): 2
💾 Cargando datos a la base de datos...
✅ Alumnos nuevos agregados: 120
🔄 Alumnos actualizados: 28
✅ ¡Proceso completado exitosamente!
```

---

## ⚠️ Errores Comunes

### ❌ "No se encontró la columna de expediente"
**Solución:** Asegúrate de que tu archivo tenga una columna llamada "Expediente", "No. Expediente" o similar.

### ❌ "No se encontró la columna de nombre"
**Solución:** Verifica que exista una columna "Nombre", "Nombre Completo" o similar.

### ⚠️ "Filas omitidas (datos incompletos)"
**Causa:** Algunas filas tienen celdas vacías en Expediente o Nombre.
**Solución:** Revisa el archivo y completa los datos faltantes.

---

## 💡 Mejores Prácticas

1. ✅ **Limpia los datos primero**: Elimina filas vacías o incompletas
2. ✅ **Usa nombres de columna estándar**: "Expediente" y "Nombre"
3. ✅ **Verifica la codificación**: Para CSV usa UTF-8
4. ✅ **Revisa los logs**: Lee el resumen para detectar problemas
5. ✅ **Haz backups regulares**: Exporta desde el Buscador

---

## 🔄 Flujo Recomendado

```
1. Recibe archivo oficial de alumnos
   ↓
2. Revisa que tenga columnas correctas
   ↓
3. Carga el archivo en esta sección
   ↓
4. Revisa el resumen de carga
   ↓
5. Ve al Buscador para gestionar autorizaciones
   ↓
6. Exporta backup periódicamente(o backup automatico)
```
