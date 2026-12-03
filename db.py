import sqlite3
from pathlib import Path

from colorama import Fore

BASE_DIR = Path(__file__).resolve().parent
DB_NAME = str(BASE_DIR / "inventario.db")


def crear_conexion():
    """Crea la conexión y la tabla productos si no existe."""
    conn = None
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                cantidad INTEGER NOT NULL,
                precio REAL NOT NULL,
                categoria TEXT
            )
        """)
        conn.commit()
        print(Fore.CYAN + "Conexión inicializada.")
        return conn
    except sqlite3.Error as e:
        print(Fore.RED + f"Error al crear la base de datos: {e}")
        if conn is not None:
            conn.close()
        return None


def reset_tabla(conn):
    """Borra todos los productos y reinicia el contador de ID."""
    if conn is None:
        print(Fore.RED + "No hay una conexión activa.")
        return

    confirm = input(Fore.YELLOW + "¿Seguro que querés borrar TODOS los productos? (s/n): ")
    if confirm.lower() == "s":
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM productos")
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='productos'")
            conn.commit()
            print(Fore.GREEN + "Tabla reseteada correctamente.")
        except sqlite3.Error as e:
            conn.rollback()
            print(Fore.RED + f"Error al resetear: {e}")


def cerrar_conexion(conn):
    """Cierra la conexión de forma segura."""
    if conn is None:
        return

    try:
        conn.close()
        print(Fore.CYAN + "Conexión cerrada.")
    except sqlite3.Error as e:
        print(Fore.RED + f"Error al cerrar la conexión: {e}")