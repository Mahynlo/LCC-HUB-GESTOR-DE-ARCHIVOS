# Requerimientos del Proyecto - LCC HUB

Este documento sintetiza las características y requerimientos absolutos que cubre este sistema de software para el equipo administrativo. No contiene código, sino los Casos de Uso del negocio.

## 🎯 Objetivo General
"Desarrollar una aplicación de escritorio robusta con interfaz de usuario (Flet) que agilice y valide los reportes masivos de alumnos, reduciendo los tiempos en actividades repetitivas de Control Administrativo a través de transformaciones algorítmicas de Excel y CSV".

## ✅ Casos de Uso Completados (Features)

### 1. Ordenamiento Inteligente de Columnas (Estandarización)
- **El usuario puede** cargar un CSV caótico proveniente del sistema escolar y, con un solo clic, el programa lo reordenará acorde al formato "LCC HUB".
- **Requisito crítico:** Eliminar columnas irrelevantes, respetar la integridad de las fechas de alta y mantener expedientes como llaves maestras sin destruir su formato.

### 2. Limpieza de Formularios (Sanitización)
- **El usuario puede** seleccionar un archivo para purificar errores de captura humana.
- **Micro-automatizaciones:** Remover comillas sueltas, sustituir espacios dobles, remover símbolos inválidos, y homologar niveles de inglés en enteros de formato simple.

### 3. Comparador Estructural
- **El usuario puede** cruzar el documento resultante con la "Plantilla Base Oficial".
- El sistema alerta mediante color y advertencias textuales si el archivo posee columnas demás, si tiene registros vacíos y si los correos electrónicos obedecen la sintaxis correcta antes de dar el "Visto Bueno".

### 4. Sistema Extractor Inteligente
- **El usuario puede** solicitar listados específicos en el mar de 15,000 celdas.
- Pide las matrículas separadas por coma, y el software extrae solo las celdas de dichos expedientes (Recorte Horizontal).
- Modos "Pocos a Poco" solicitando únicamente 3 columnas vitales obviando las otras 30 (Recorte Vertical).

### 5. Bases de Datos Locales (Protección y Privacidad)
- Para que la extracción de datos sensibles no sea libre para cualquiera con el programa, existe un registro SQLite incrustado.
- El sistema **verificará que los expedientes extraídos estén legalmente registrados** y aceptados en la lista de Autorizados del sistema "alumnos.db" antes de generar un documento final. 

## 💻 Requerimientos Operativos
- **Plataforma:** Windows (Testeado) / macOS.
- **Motor:** Python 3.10+ (Basado en `flet` local y `pandas` backend).
- **Procesamiento:** Operaciones en memoria RAM (Zero cloud dependencies para proteger privacidad escolar).
- **Ejecución de Usuarios Finales:** No requiere consola, sino interacción 100% gráfica en ventanas estilo Desktop App.
