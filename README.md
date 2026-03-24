# Gestor de Archivos de datos de Alumnos para LCC HUB

Una aplicación de escritorio desarrollada con Flet para gestionar y procesar archivos CSV del sistema LCC HUB. Permite ordenar columnas según un estándar definido y comparar archivos CSV para detectar diferencias.

![alt text](assets/Buscador_app.png)

## 🚀 Características

- **Ordenamiento de Columnas**: Reorganiza las columnas de un archivo CSV según un orden predefinido que coincide con el estándar de LCC HUB
- **Comparación de Archivos**: Compara dos archivos CSV para detectar:
  - Diferencias en columnas (faltantes o extras)
  - Diferencias en el orden de las columnas
  - Diferencias en formatos de llenado de datos
- **Interfaz Gráfica Intuitiva**: Aplicación de escritorio fácil de usar construida con Flet
- **Logs en Tiempo Real**: Visualiza los resultados de las operaciones en pestañas separadas
- **Memoria de Archivos**: Recuerda los últimos nombres de archivos utilizados

## 📋 Requisitos

- Python 3.7 o superior
- Dependencias listadas en `requirements.txt`:
  - flet
  - pandas

## 🔧 Instalación

1. Clona o descarga este repositorio (o ingresa a la carpeta del proyecto si ya lo descargaste).

2. **(Opcional pero recomendado)** Crea y activa un entorno virtual (`venv`) para no hacer conflictos con los archivos de tu sistema:

*En Windows:*
```bash
python -m venv venv
venv\Scripts\activate
```

*En macOS y Linux:*
```bash
python3 -m venv venv
source venv/bin/activate
```

3. Instala todas las dependencias (incluyendo el compilador):
```bash
pip install -r requirements.txt
```

## 📦 Compilación (Generar .exe)

Para crear el ejecutable de Windows y distribuirlo a computadoras que no tengan Python instalado, debes utilizar el archivo `main.spec` previamente configurado con todos los recursos visuales y dependencias ocultas vitales.

1. Instala PyInstaller:
```bash
pip install pyinstaller
```
2. Compila el proyecto:
```bash
pyinstaller main.spec --clean
```
El archivo ejecutable listo para distribuirse aparecerá dentro de la nueva carpeta `dist/`.

## 📁 Estructura del Proyecto

```
ordenar_datos_lcchub/
│
├── main.py                    # Aplicación principal con interfaz Flet
├── ordenar_columnas.py        # Módulo para ordenar columnas de CSV
├── comparador.py              # Módulo para comparar archivos CSV
├── requirements.txt           # Dependencias del proyecto
├── README.md                  # Este archivo
│
├── data/                      # Carpeta con archivos de entrada
│   ├── Formato_LCCHub.csv    # Archivo de referencia para comparaciones
│   └── [otros archivos CSV]   # Archivos a procesar
│
└── output/                    # Carpeta con archivos generados
    └── [archivos procesados]  # Resultados del ordenamiento
```

## 🎮 Uso

### Ejecutar la aplicación

```bash
flet run main.py
```

O simplemente:

```bash
python main.py
```

### Interfaz de Usuario

La aplicación cuenta con dos funciones principales:

#### 1. Ordenar Columnas
1. Ingresa el nombre del archivo CSV a procesar (debe estar en la carpeta `data/`)
2. Ingresa el nombre para el archivo de salida
3. Haz clic en **"Ordenar columnas"**
4. El archivo ordenado se guardará en la carpeta `output/`
5. Los logs del proceso aparecerán en la pestaña **"Ordenamiento"**

#### 2. Comparar con Referencia
1. Selecciona un archivo CSV o Excel usando el selector de archivos
2. Haz clic en **"Comparar con referencia"**
3. La comparación se realizará contra el archivo de referencia `Formato_LCCHub.csv`
4. Los logs del proceso aparecerán en la pestaña **"Comparación"**

### Columnas Estándar

El sistema organiza los archivos CSV según el siguiente orden de columnas:

1. NOMBRE PROGRAMA
2. CLAVE PROGRAMA
3. PLAN
4. EXPEDIENTE
5. NOMBRE
6. STATUS ALUMNO
7. CRED.PASANTE
8. CRED.APROB.
9. PROM.KDXS
10. PROM.PERIODO
11. MAT.APROB.
12. MAT.REP.
13. MATERIAS REPROBADAS
14. MATERIAS ACREDITADAS
15. MATERIAS INSCRITAS
16. MATERIAS SEGUNDA INSCR
17. MATERIAS TERCERA INSCR
18. MATERIAS BAJAS VOLUNTARIAS
19. CRED.INSC.
20. NIVEL/CICLO INGLES
21. CORREO
22. CRED CULT
23. CRED DEP
24. PRACTICA PROFESIONAL ESTATUS Y CICLO
25. SERVICIOSOCIALMATERIAESTATUS-CICLO
26. EGEL-TESTIMONIO

## 🔍 Funcionalidades Detalladas

### Ordenamiento de Columnas
- Detecta automáticamente el encoding del archivo (UTF-8 o Latin1)
- Identifica columnas faltantes en el archivo
- Identifica columnas extras no contempladas en el estándar
- Reorganiza las columnas según el orden de referencia
- Guarda el archivo procesado manteniendo todos los datos

### Comparación de Archivos
- Compara el número total de columnas
- Detecta columnas presentes en un archivo pero no en el otro
- Identifica diferencias en el orden de las columnas
- Analiza los formatos de llenado de cada columna
- Muestra ejemplos de valores para cada formato detectado

## 💾 Almacenamiento Local

La aplicación guarda automáticamente:
- El último nombre de archivo ingresado
- El último nombre de archivo de salida

Estos valores se restauran al reabrir la aplicación.

## 🛠️ Tecnologías Utilizadas

- **Flet**: Framework para crear aplicaciones de escritorio multiplataforma
- **Pandas**: Procesamiento y análisis de datos CSV
- **Python**: Lenguaje de programación base

## 📝 Notas

- Los archivos de entrada pueden estar en cualquier ubicación (usa el selector de archivos)
- Los archivos procesados se guardan en la ubicación que especifiques o en `output/` por defecto
- El archivo de referencia para comparaciones es `Formato_LCCHub.csv`
- La aplicación maneja automáticamente diferentes encodings (UTF-8 y Latin1)
- Soporta archivos CSV y Excel (.xlsx, .xlsm, .xls)

## 👨‍💻 Desarrollo

Este proyecto fue desarrollado como parte del Servicio Social LCC HUB para facilitar el procesamiento y validación de datos de alumnos.