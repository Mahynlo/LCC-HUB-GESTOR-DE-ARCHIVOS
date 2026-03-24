"""
Módulo para gestionar la base de datos de alumnos y autorizaciones
"""
import sqlite3
from pathlib import Path
from datetime import datetime
from typing import List, Tuple, Optional


class DatabaseManager:
    """Gestor de base de datos para alumnos y autorizaciones"""
    
    def __init__(self, db_path: str = "storage/data/alumnos.db"):
        """
        Inicializa el gestor de base de datos
        
        Args:
            db_path: Ruta al archivo de base de datos SQLite
        """
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._crear_tablas()
    
    def _get_connection(self):
        """Obtiene una conexión a la base de datos"""
        return sqlite3.connect(self.db_path)
    
    def _crear_tablas(self):
        """Crea las tablas necesarias si no existen"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # Tabla de alumnos
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS alumnos (
                expediente TEXT PRIMARY KEY,
                nombre TEXT NOT NULL,
                fecha_carga TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Tabla de autorizaciones (firmas)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS autorizaciones (
                expediente TEXT PRIMARY KEY,
                autorizado BOOLEAN NOT NULL DEFAULT 0,
                fecha_modificacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (expediente) REFERENCES alumnos(expediente)
            )
        """)
        
        conn.commit()
        conn.close()
    
    def cargar_alumnos_desde_lista(self, alumnos: List[Tuple[str, str]]) -> Tuple[int, int]:
        """
        Carga múltiples alumnos a la base de datos
        
        Args:
            alumnos: Lista de tuplas (expediente, nombre)
        
        Returns:
            Tupla con (cantidad_nuevos, cantidad_actualizados)
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        nuevos = 0
        actualizados = 0
        
        for expediente, nombre in alumnos:
            # Verificar si el alumno ya existe
            cursor.execute("SELECT expediente FROM alumnos WHERE expediente = ?", (expediente,))
            existe = cursor.fetchone()
            
            if existe:
                # Actualizar nombre si cambió
                cursor.execute(
                    "UPDATE alumnos SET nombre = ?, fecha_carga = CURRENT_TIMESTAMP WHERE expediente = ?",
                    (nombre, expediente)
                )
                actualizados += 1
            else:
                # Insertar nuevo alumno
                cursor.execute(
                    "INSERT INTO alumnos (expediente, nombre) VALUES (?, ?)",
                    (expediente, nombre)
                )
                # Crear registro de autorización (por defecto no autorizado)
                cursor.execute(
                    "INSERT INTO autorizaciones (expediente, autorizado) VALUES (?, 0)",
                    (expediente,)
                )
                nuevos += 1
        
        conn.commit()
        conn.close()
        
        return nuevos, actualizados
    
    
    
    def buscar_alumnos(self, query: str) -> List[Tuple[str, str, bool]]:
        """
        Búsqueda flexible por nombre con tolerancia a errores de escritura y expediente.
        Prioriza coincidencias exactas sobre coincidencias parciales.
        """

        query = query.strip().lower()
        if not query:
            return []

        # Dividir en palabras (tokens)
        tokens = query.split()

        conn = self._get_connection()
        cursor = conn.cursor()

        # 1. Búsqueda por expediente (exacta o parcial)
        cursor.execute("""
            SELECT a.expediente, a.nombre, COALESCE(au.autorizado, 0) AS autorizado
            FROM alumnos a
            LEFT JOIN autorizaciones au ON a.expediente = au.expediente
            WHERE a.expediente LIKE ?
            ORDER BY a.nombre ASC
        """, (f"%{query}%",))
        
        resultados_expediente = cursor.fetchall()
        if resultados_expediente:
            conn.close()
            return resultados_expediente

        # 2. Búsqueda exacta por nombre (todas las palabras coinciden exactamente)
        sql_exacto = """
            SELECT a.expediente, a.nombre, COALESCE(au.autorizado, 0) AS autorizado
            FROM alumnos a
            LEFT JOIN autorizaciones au ON a.expediente = au.expediente
            WHERE 1 = 1
        """
        params_exacto = []
        for token in tokens:
            sql_exacto += " AND LOWER(a.nombre) LIKE ?"
            params_exacto.append(f"%{token}%")
        
        cursor.execute(sql_exacto, params_exacto)
        resultados_exactos = cursor.fetchall()
        
        # Si hay coincidencias exactas y son pocas (≤3), retornar solo esas
        if resultados_exactos and len(resultados_exactos) <= 3:
            conn.close()
            return resultados_exactos

        # 3. Si no hay coincidencias exactas o hay muchas, hacer búsqueda fuzzy
        cursor.execute("""
            SELECT a.expediente, a.nombre, COALESCE(au.autorizado, 0) AS autorizado
            FROM alumnos a
            LEFT JOIN autorizaciones au ON a.expediente = au.expediente
        """)
        
        todos_alumnos = cursor.fetchall()
        conn.close()

        # 4. Calcular similitud para cada alumno
        resultados_con_score = []
        
        for expediente, nombre, autorizado in todos_alumnos:
            nombre_lower = nombre.lower()
            palabras_nombre = nombre_lower.split()
            
            # Calcular score de similitud
            score = 0
            coincidencias_exactas = 0
            
            for token_busqueda in tokens:
                mejor_match_palabra = 0
                match_exacto = False
                
                for palabra_nombre in palabras_nombre:
                    # Verificar coincidencia exacta
                    if token_busqueda == palabra_nombre:
                        mejor_match_palabra = 1.0
                        match_exacto = True
                        break
                    
                    # Similitud por subsecuencia común
                    similitud = self._calcular_similitud(token_busqueda, palabra_nombre)
                    mejor_match_palabra = max(mejor_match_palabra, similitud)
                
                if match_exacto:
                    coincidencias_exactas += 1
                
                score += mejor_match_palabra
            
            # Normalizar score (promedio de similitudes)
            score_normalizado = score / len(tokens) if tokens else 0
            
            # Bonus por coincidencias exactas (priorizar coincidencias perfectas)
            porcentaje_exactas = coincidencias_exactas / len(tokens) if tokens else 0
            score_final = score_normalizado + (porcentaje_exactas * 0.5)  # Boost para exactas
            
            # Umbral de similitud más estricto
            # Si tiene muchas palabras (4+), requerir que al menos la mitad coincidan exactamente
            if len(tokens) >= 4:
                if coincidencias_exactas < len(tokens) / 2:
                    continue  # Saltar este resultado
                umbral = 0.90
            elif coincidencias_exactas > 0:
                umbral = 0.85
            else:
                umbral = 0.75  # Más estricto que antes (era 0.6)
            
            if score_normalizado >= umbral:
                resultados_con_score.append((expediente, nombre, autorizado, score_final))
        
        # Ordenar por score descendente (más relevante primero)
        resultados_con_score.sort(key=lambda x: x[3], reverse=True)
        
        # Si el mejor resultado tiene score muy alto (>1.3) y es único, retornar solo ese
        if resultados_con_score and resultados_con_score[0][3] > 1.3:
            if len(resultados_con_score) == 1 or (resultados_con_score[0][3] - resultados_con_score[1][3]) > 0.3:
                return [(resultados_con_score[0][0], resultados_con_score[0][1], resultados_con_score[0][2])]
        
        # Retornar solo los primeros 10 resultados más relevantes
        return [(exp, nom, aut) for exp, nom, aut, _ in resultados_con_score[:10]]
    
    def _calcular_similitud(self, palabra1: str, palabra2: str) -> float:
        """
        Calcula la similitud entre dos palabras usando distancia de edición simplificada.
        Retorna un valor entre 0.0 (sin similitud) y 1.0 (idénticas).
        """
        # Si alguna está contenida en la otra, alta similitud
        if palabra1 in palabra2 or palabra2 in palabra1:
            return 0.95
        
        # Longitud de las palabras
        len1, len2 = len(palabra1), len(palabra2)
        
        # Si la diferencia de longitud es muy grande, baja similitud
        if abs(len1 - len2) > max(len1, len2) * 0.5:
            return 0.3
        
        # Calcular caracteres en común
        caracteres_comunes = 0
        palabra2_chars = list(palabra2)
        
        for char in palabra1:
            if char in palabra2_chars:
                caracteres_comunes += 1
                palabra2_chars.remove(char)
        
        # Similitud basada en caracteres comunes
        max_len = max(len1, len2)
        similitud_base = caracteres_comunes / max_len if max_len > 0 else 0
        
        # Bonus si empiezan igual (primeras 2-3 letras)
        prefijo_len = min(3, len1, len2)
        if palabra1[:prefijo_len] == palabra2[:prefijo_len]:
            similitud_base += 0.2
        
        return min(similitud_base, 1.0)

    def establecer_autorizacion(self, expediente: str, autorizado: bool) -> bool:
        """
        Establece el estado de autorización de un alumno
        
        Args:
            expediente: Expediente del alumno
            autorizado: True para añadir autorización, False para quitar
        
        Returns:
            True si se actualizó correctamente, False si el alumno no existe
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # Verificar que el alumno existe
        cursor.execute("SELECT expediente FROM alumnos WHERE expediente = ?", (expediente,))
        if not cursor.fetchone():
            conn.close()
            return False
        
        # Actualizar o insertar autorización
        cursor.execute("""
            INSERT INTO autorizaciones (expediente, autorizado, fecha_modificacion)
            VALUES (?, ?, CURRENT_TIMESTAMP)
            ON CONFLICT(expediente) DO UPDATE SET
                autorizado = excluded.autorizado,
                fecha_modificacion = CURRENT_TIMESTAMP
        """, (expediente, 1 if autorizado else 0))
        
        conn.commit()
        conn.close()
        
        return True
    
    def obtener_estado_autorizacion(self, expediente: str) -> Optional[bool]:
        """
        Obtiene el estado de autorización de un alumno
        Args:
            expediente: Expediente del alumno
        
        Returns:
            True si está autorizado, False si no, None si no existe
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT autorizado FROM autorizaciones WHERE expediente = ?
        """, (expediente,))
        
        resultado = cursor.fetchone()
        conn.close()
        
        if resultado:
            return bool(resultado[0])
        return None
    
    def obtener_estadisticas(self) -> dict:
        """
        Obtiene estadísticas de la base de datos
        
        Returns:
            Diccionario con estadísticas
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # Total de alumnos
        cursor.execute("SELECT COUNT(*) FROM alumnos")
        total_alumnos = cursor.fetchone()[0]
        
        # Total autorizados
        cursor.execute("SELECT COUNT(*) FROM autorizaciones WHERE autorizado = 1")
        total_autorizados = cursor.fetchone()[0]
        
        # Total no autorizados
        cursor.execute("SELECT COUNT(*) FROM autorizaciones WHERE autorizado = 0")
        total_no_autorizados = cursor.fetchone()[0]
        
        conn.close()
        
        return {
            "total_alumnos": total_alumnos,
            "autorizados": total_autorizados,
            "no_autorizados": total_no_autorizados,
        }
    
    def obtener_alumnos_autorizados(self) -> List[Tuple[str, str]]:
        """
        Obtiene la lista de alumnos que autorizaron el uso de sus datos
        
        Returns:
            Lista de tuplas (expediente, nombre) de alumnos autorizados
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT a.expediente, a.nombre
            FROM alumnos a
            INNER JOIN autorizaciones au ON a.expediente = au.expediente
            WHERE au.autorizado = 1
            ORDER BY a.nombre
        """)
        
        resultados = cursor.fetchall()
        conn.close()
        
        return resultados
    
    def limpiar_base_datos(self):
        """Elimina todos los registros de la base de datos"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute("DELETE FROM autorizaciones")
        cursor.execute("DELETE FROM alumnos")
        
        conn.commit()
        conn.close()
