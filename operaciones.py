import sqlite3
from colorama import Fore


def registrar_producto(conn):
    try:
        nombre = input("Nombre del producto: ").strip()
        if not nombre:
            raise ValueError("El nombre no puede estar vacío (NOT NULL).")

        descripcion = input("Descripción: ").strip() or None

        cantidad = int(input("Cantidad: "))
        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")

        precio = float(input("Precio: "))
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")

        categoria = input("Categoría: ").strip() or None

        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
            VALUES (?, ?, ?, ?, ?)
        """, (nombre, descripcion, cantidad, precio, categoria))
        conn.commit()
        print(Fore.GREEN + f"Producto '{nombre}' registrado con ID {cursor.lastrowid}.")

    except ValueError as e:
        print(Fore.RED + f"Dato inválido: {e}")
    except sqlite3.Error as e:
        print(Fore.RED + f"Error de base de datos: {e}")


def visualizar_productos(conn):
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM productos")
        productos = cursor.fetchall()

        if not productos:
            print(Fore.YELLOW + "No hay productos registrados.")
            return

        print(Fore.CYAN + "\n--- LISTA DE PRODUCTOS ---")
        for p in productos:
            print(f"ID: {p[0]} | Nombre: {p[1]} | Desc: {p[2] or '-'} | "
                  f"Cant: {p[3]} | Precio: ${p[4]:.2f} | Cat: {p[5] or '-'}")
    except sqlite3.Error as e:
        print(Fore.RED + f"Error al leer productos: {e}")


def actualizar_producto(conn):
    try:
        id_prod = int(input("ID del producto a actualizar: "))
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM productos WHERE id = ?", (id_prod,))
        prod = cursor.fetchone()

        if prod is None:
            print(Fore.YELLOW + f"No existe un producto con ID {id_prod}.")
            return

        print(Fore.CYAN + f"Producto actual: {prod}")
        print("Dejá vacío para mantener el valor actual.")

        nombre = input(f"Nuevo nombre ({prod[1]}): ").strip() or prod[1]
        descripcion = input(f"Nueva descripción ({prod[2]}): ").strip() or prod[2]

        opcion = input("¿Querés (1) fijar nueva cantidad o (2) sumar/restar? [1/2]: ").strip()
        if opcion == "2":
            ajuste = int(input("Ingresá un número (positivo suma, negativo resta): "))
            nueva_cantidad = prod[3] + ajuste
        else:
            nueva_cantidad = int(input(f"Nueva cantidad ({prod[3]}): ") or prod[3])

        precio = float(input(f"Nuevo precio ({prod[4]}): ") or prod[4])
        if nueva_cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")

        categoria = input(f"Nueva categoría ({prod[5]}): ").strip() or prod[5]

        cursor.execute("""
            UPDATE productos
            SET nombre=?, descripcion=?, cantidad=?, precio=?, categoria=?
            WHERE id=?
        """, (nombre, descripcion, nueva_cantidad, precio, categoria, id_prod))
        conn.commit()
        print(Fore.GREEN + "Producto actualizado correctamente.")

    except ValueError as e:
        print(Fore.RED + f"Dato inválido: {e}")
    except sqlite3.Error as e:
        conn.rollback()
        print(Fore.RED + f"Error al actualizar: {e}")


def eliminar_producto(conn):
    try:
        id_prod = int(input("ID del producto a eliminar: "))
        cursor = conn.cursor()
        cursor.execute("SELECT nombre FROM productos WHERE id = ?", (id_prod,))
        prod = cursor.fetchone()

        if prod is None:
            print(Fore.YELLOW + f"No existe un producto con ID {id_prod}.")
            return

        confirm = input(Fore.YELLOW + f"¿Eliminar '{prod[0]}'? (s/n): ")
        if confirm.lower() == "s":
            cursor.execute("DELETE FROM productos WHERE id = ?", (id_prod,))
            conn.commit()
            print(Fore.GREEN + "Producto eliminado.")
    except ValueError:
        print(Fore.RED + "El ID debe ser un número entero.")
    except sqlite3.Error as e:
        print(Fore.RED + f"Error al eliminar: {e}")


def buscar_producto(conn):
    try:
        print("Buscar por: 1) ID  2) Nombre  3) Categoría")
        opcion = input("Opción: ").strip()
        cursor = conn.cursor()

        if opcion == "1":
            id_prod = int(input("ID: "))
            cursor.execute("SELECT * FROM productos WHERE id = ?", (id_prod,))
        elif opcion == "2":
            nombre = input("Nombre (coincidencia parcial): ").strip()
            cursor.execute("SELECT * FROM productos WHERE nombre LIKE ?", (f"%{nombre}%",))
        elif opcion == "3":
            cat = input("Categoría: ").strip()
            cursor.execute("SELECT * FROM productos WHERE categoria LIKE ?", (f"%{cat}%",))
        else:
            print(Fore.RED + "Opción inválida.")
            return

        resultados = cursor.fetchall()
        if not resultados:
            print(Fore.YELLOW + "Sin resultados.")
        else:
            for p in resultados:
                print(f"ID: {p[0]} | {p[1]} | Cant: {p[3]} | Precio: ${p[4]:.2f} | Cat: {p[5] or '-'}")
    except ValueError:
        print(Fore.RED + "Entrada inválida.")
    except sqlite3.Error as e:
        print(Fore.RED + f"Error en búsqueda: {e}")


def reporte_bajo_stock(conn):
    try:
        limite = int(input("Mostrar productos con cantidad ≤ a: "))
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM productos WHERE cantidad <= ?", (limite,))
        resultados = cursor.fetchall()

        if not resultados:
            print(Fore.YELLOW + "No hay productos por debajo del límite.")
            return

        print(Fore.CYAN + f"\n--- PRODUCTOS CON STOCK ≤ {limite} ---")
        for p in resultados:
            print(f"ID: {p[0]} | {p[1]} | Cant: {p[3]} | Cat: {p[5] or '-'}")
    except ValueError:
        print(Fore.RED + "El límite debe ser un número entero.")
    except sqlite3.Error as e:
        print(Fore.RED + f"Error en reporte: {e}")