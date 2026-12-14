
import sqlite3


DATABASE_NAME = "network_monitor.db"


def obtener_conexion():

    return sqlite3.connect(DATABASE_NAME)


def crear_base_datos():

    conexion = obtener_conexion()

    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS registros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ip TEXT NOT NULL,
            estado TEXT NOT NULL,
            latencia INTEGER,
            fecha_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conexion.commit()
    conexion.close()

    print("Base de datos creada correctamente")


def guardar_registro(ip, estado, latencia):

    conexion = obtener_conexion()

    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO registros (ip, estado, latencia)
        VALUES (?, ?, ?)
    """, (ip, estado, latencia))

    conexion.commit()
    conexion.close()


def consultar_historial():

    conexion = obtener_conexion()

    conexion.row_factory = sqlite3.Row

    cursor = conexion.cursor()

    cursor.execute("""
        SELECT * FROM registros
        ORDER BY fecha_hora DESC
    """)

    registros = cursor.fetchall()

    conexion.close()

    return [dict(registro) for registro in registros]
