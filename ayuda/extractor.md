# 🔧 Herramienta: Extractor de Datos

El **Extractor** permite obtener subconjuntos de datos de tus archivos CSV/Excel, filtrando por columnas o filas específicas.

## 📋 ¿Qué hace?

Permite extraer:
- 📊 **Columnas específicas**: Solo las columnas que necesitas
- 📄 **Filas específicas**: Alumnos por expediente o nombre
- 🎯 **Combinación**: Columnas + Criterios de búsqueda

---

## 🎯 Modos de Extracción

### 1️⃣ Extracción Combinada (Recomendado)

Extrae columnas específicas Y filtra por criterios en una sola operación.

#### Pasos:
1. **Selecciona un archivo** (columna izquierda)
2. **Define columnas a extraer** (separadas por comas) y por defecto se requieren las siguintes columnas para el formato lcc:
   ```
   NOMBRE PROGRAMA, CLAVE PROGRAMA, PLAN, EXPEDIENTE, NOMBRE, STATUS ALUMNO, CRED.PASANTE, CRED.APROB., PROM.KDXS, PROM.PERIODO, MAT.APROB., MAT.REP., MATERIAS ACREDITADAS, MATERIAS INSCRITAS, MATERIAS SEGUNDA INSCR, MATERIAS TERCERA INSCR, MATERIAS REPROBADAS, MATERIAS BAJAS VOLUNTARIAS, CRED.INSC., NIVEL/CICLO INGLES, CORREO, CRED CULT, CRED DEP, PRACTICA PROFESIONAL ESTATUS Y CICLO, SERVICIOSOCIALMATERIAESTATUS-CICLO, EGEL-TESTIMONIO
   ```
3. **Define criterios de búsqueda** (uno por línea):
   ```
   202312345 | Juan Pérez
   202312346 | María López
   202312347
   ```
4. **Configura salida**:
   - Nombre del archivo: `alumnos_filtrados`
   - Formato: CSV o Excel
   - Ruta: `output/` (o ruta personalizada)
5. Presiona **"Extraer Datos"**

#### Formato de Criterios:
```
EXPEDIENTE | NOMBRE (opcional, solo referencia)
```

**Ejemplos:**
```
202312345 | Juan Pérez García
202312346
A01234567 | María López
```

> 💡 **Nota**: La búsqueda se realiza SOLO por expediente. El nombre es solo para tu referencia.

---

### 2️⃣ Extraer Solo Columnas

Extrae columnas completas sin filtrar filas.

#### Pasos:
1. **Lista las columnas** separadas por comas:
   ```
   NOMBRE PROGRAMA, CLAVE PROGRAMA, PLAN, EXPEDIENTE, NOMBRE, STATUS ALUMNO, CRED.PASANTE, CRED.APROB., PROM.KDXS, PROM.PERIODO, MAT.APROB., MAT.REP., MATERIAS ACREDITADAS, MATERIAS INSCRITAS, MATERIAS SEGUNDA INSCR, MATERIAS TERCERA INSCR, MATERIAS REPROBADAS, MATERIAS BAJAS VOLUNTARIAS, CRED.INSC., NIVEL/CICLO INGLES, CORREO, CRED CULT, CRED DEP, PRACTICA PROFESIONAL ESTATUS Y CICLO, SERVICIOSOCIALMATERIAESTATUS-CICLO, EGEL-TESTIMONIO
   ```
2. **Configura salida**
3. Presiona **"Extraer Datos"**

**Resultado:** Archivo con solo esas columnas, todas las filas.

---

## 💡 Consejos Pro

1. 🔍 **Verifica logs**: Lee los mensajes para detectar problemas
2. 💾 **Prueba primero**: Extrae 2-3 registros para verificar resultado si tienes dudas
3. 📊 **Compara después**: Usa "Comparar" para validar estructura del resultado
