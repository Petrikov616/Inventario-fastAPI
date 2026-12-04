from pathlib import Path
import sqlite3

RUTA_PROYECTO = Path(__file__).resolve().parent.parent
RUTA_DATOS = RUTA_PROYECTO / "data"
RUTA_BASE_DATOS = RUTA_DATOS / "inventario.db"

def obtener_conexion():
    RUTA_DATOS.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(RUTA_BASE_DATOS)

def crear_tabla():
    conexion  = obtener_conexion()


    conexion.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            precio REAL NOT NULL,
            cantidad INTEGER NOT NULL
            )
    """)

    conexion.commit()
    conexion.close()