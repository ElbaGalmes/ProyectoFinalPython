from colorama import init, Fore, Style
from db import crear_conexion, reset_tabla, cerrar_conexion
from operaciones import (
    registrar_producto, visualizar_productos, actualizar_producto,
    eliminar_producto, buscar_producto, reporte_bajo_stock
)

init(autoreset=True)


def menu():
    conn = crear_conexion()
    if conn is None:
        return

    try:
        while True:
            print(Fore.BLUE + Style.BRIGHT + "\n===== SISTEMA DE INVENTARIO =====")
            print("1. Registrar producto")
            print("2. Visualizar productos")
            print("3. Actualizar producto")
            print("4. Eliminar producto")
            print("5. Buscar producto")
            print("6. Reporte de bajo stock")
            print("7. Resetear tabla")
            print("0. Salir")

            opcion = input("Elegí una opción: ").strip()

            if opcion == "1":
                registrar_producto(conn)
            elif opcion == "2":
                visualizar_productos(conn)
            elif opcion == "3":
                actualizar_producto(conn)
            elif opcion == "4":
                eliminar_producto(conn)
            elif opcion == "5":
                buscar_producto(conn)
            elif opcion == "6":
                reporte_bajo_stock(conn)
            elif opcion == "7":
                reset_tabla(conn)
            elif opcion == "0":
                print(Fore.CYAN + "Saliendo del sistema...")
                break
            else:
                print(Fore.RED + "Opción inválida.")
    finally:
        cerrar_conexion(conn)


if __name__ == "__main__":
    menu()