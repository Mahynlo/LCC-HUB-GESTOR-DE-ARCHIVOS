# 🔍 Buscador de Alumnos

El **Buscador de Alumnos** permite buscar estudiantes en la base de datos y gestionar sus autorizaciones para el uso de datos personales.

## 📋 ¿Qué hace esta sección?

Esta funcionalidad es esencial para:
1. Buscar alumnos rápidamente por nombre o expediente (con tolerancia a errores de escritura)
2. Visualizar el estado de autorización de cada alumno
3. Marcar o desmarcar alumnos que han autorizado el uso de sus datos
4. Exportar listas de alumnos según su estado de autorización
5. Crear backups automáticos y manuales de la base de datos

---

## 🎯 Cómo usar el Buscador

### Paso 1: Cargar Alumnos
Primero debes tener alumnos en la base de datos. Ve a **"Cargar Datos Oficiales"** para importar un archivo CSV/Excel con información de alumnos.

### Paso 2: Buscar Alumnos
1. Escribe en el campo de búsqueda:
   - El **nombre** del alumno (ej: "Juan Pérez")
   - El **número de expediente** (ej: "202312345")
2. Presiona **Enter** o el botón **"Buscar"**
3. Los resultados aparecerán en tarjetas debajo

**🎯 Búsqueda inteligente:**
- La búsqueda tolera errores de escritura (ej: "gaspar armado" encuentra "gaspar armando")
- No distingue mayúsculas/minúsculas
- Busca coincidencias parciales en nombres

### Paso 3: Gestionar Autorizaciones
Cada tarjeta de alumno muestra:
- 📄 **Expediente**: Número de expediente único
- 👤 **Nombre**: Nombre completo del alumno
- ✅/❌ **Estado**: Si está autorizado o no

**Para cambiar el estado:**
- Si **NO está autorizado**: Presiona el botón **"Añadir"** (verde) para marcarlo como autorizado
- Si **está autorizado**: Presiona el botón **"Quitar"** (rojo) para remover la autorización

> 💡 **Tip**: Verás una notificación confirmando cada cambio y se creará un backup automático

### Paso 4: Exportar Listas

Tienes **4 opciones de exportación**:

1. **📗 Exportar Autorizados** (botón verde)
   - Exporta solo los alumnos que autorizaron
   - Ideal para generar listas oficiales de autorizados

2. **📙 Exportar No Autorizados** (botón naranja)
   - Exporta solo los alumnos que NO autorizaron
   - Útil para hacer seguimiento de pendientes

3. **📘 Exportar Todos (Backup)** (botón azul)
   - Exporta todos los alumnos con su estado de autorización
   - Incluye columna "Autorizado" (Sí/No)
   - Perfecto para respaldos completos

4. **💾 Backup Automático** (botón morado con ícono de backup)
   - Crea un backup en `storage/backup/`
   - El archivo se nombra con la fecha del día
   - Útil para crear respaldos manuales rápidos

**Al exportar:**
1. Se abrirá un diálogo para guardar el archivo
2. Elige el formato:
   - **CSV** (.csv): Compatible con Excel y hojas de cálculo
   - **Excel** (.xlsx): Formato nativo de Microsoft Excel (recomendado)
3. El archivo incluirá: Expediente, Nombre y Estado (según el tipo de exportación)

---

## 💾 Sistema de Backups Automáticos

### ✨ Características del Sistema de Backup

**Backups automáticos:**
- Se crean **automáticamente** cada vez que añades o quitas una autorización
- El botón de backup se ilumina en **verde** durante 2 segundos cuando se guarda
- El tooltip muestra el nombre del archivo guardado
- No interrumpe tu trabajo (funciona en segundo plano)

**Organización de backups:**
- Se guardan en la carpeta `storage/backup/`
- **Un backup por día**: Si haces múltiples cambios en el mismo día, se sobrescribe el backup
- Formato de nombre: `backup_todos_YYYYMMDD.xlsx` (ej: `backup_todos_20251206.xlsx`)
- **Retención de 90 días**: Los backups más antiguos de 90 días se eliminan automáticamente

**Ventajas:**
- No acumulas cientos de archivos innecesarios
- Siempre tienes los últimos 90 días de respaldo
- Cada día tiene el estado final de las autorizaciones

---

## 📊 Estadísticas

En la parte superior verás en tiempo real:
- **📊 Total de alumnos** en la base de datos
- **✅ Alumnos autorizados**: Cantidad que dio su autorización
- **❌ No autorizados**: Alumnos sin autorización registrada

> Las estadísticas se actualizan automáticamente cada vez que cambias una autorización

---

## ⚙️ Casos de Uso

### 📝 Caso 1: Primera vez usando la aplicación
1. Ve a **"Cargar Datos Oficiales"**
2. Carga el archivo oficial con todos los alumnos
3. Regresa al **"Buscador"**
4. Busca cada alumno y marca los que autorizaron
5. Los backups se crearán automáticamente

### 🔄 Caso 2: Actualizar información
1. Si ya tienes alumnos cargados, simplemente busca y actualiza
2. Los cambios se guardan automáticamente en la base de datos
3. Se crea un backup automático con cada cambio

### 💾 Caso 3: Exportar listas específicas
1. Usa **"Exportar Autorizados"** para listas oficiales
2. Usa **"Exportar No Autorizados"** para seguimiento
3. Usa **"Exportar Todos"** para respaldos manuales completos
4. Usa el **botón de backup** para respaldos rápidos en `storage/backup/`

### 🔙 Caso 4: Restaurar desde backup
1. Ve a **"Cargar Datos Oficiales"**
2. Carga un archivo de backup (debe tener columna "Autorizado")
3. La aplicación detectará la columna y restaurará los estados

---

## ⚠️ Notas Importantes

- ✅ Los cambios se guardan **inmediatamente** en la base de datos
- 🔍 La búsqueda tolera errores de escritura (útil para nombres complicados)
- 📊 Puedes buscar por nombres **parciales** o con errores ortográficos
- 💾 Los datos persisten entre sesiones (no se pierden al cerrar la app)
- 🔄 Los backups automáticos se crean cada vez que modificas autorizaciones
- 📁 Los backups se guardan en `storage/backup/` con retención de 10 días
- 🎨 El botón de backup se ilumina en verde cuando guarda automáticamente
