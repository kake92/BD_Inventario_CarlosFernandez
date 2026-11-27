import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def conectar():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )


def listar_productos():
    conexion = conectar()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            SELECT p.id_producto, p.nombre,
                   p.precio, p.stock, c.nombre
            FROM productos p
            INNER JOIN categorias c
            ON p.id_categoria = c.id_categoria
            ORDER BY p.id_producto
        """)

        for producto in cursor.fetchall():
            print(
                producto[0],
                producto[1],
                "Precio:", producto[2],
                "Stock:", producto[3],
                "Categoria:", producto[4]
            )
    finally:
        cursor.close()
        conexion.close()


def buscar_producto():
    nombre = input("Nombre a buscar: ")

    conexion = conectar()
    cursor = conexion.cursor()

    try:
        cursor.execute(
            "SELECT * FROM productos WHERE nombre LIKE %s",
            ("%" + nombre + "%",)
        )

        resultados = cursor.fetchall()

        if not resultados:
            print("No se encontraron productos.")

        for producto in resultados:
            print(producto)
    finally:
        cursor.close()
        conexion.close()


def registrar_producto():
    nombre = input("Nombre del producto: ").strip()
    precio = float(input("Precio: "))
    stock = int(input("Cantidad: "))
    categoria = int(input("ID de categoria: "))

    if not nombre or precio < 0 or stock < 0:
        print("Datos incorrectos.")
        return

    conexion = conectar()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            INSERT INTO productos
            (nombre, precio, stock, id_categoria)
            VALUES (%s, %s, %s, %s)
        """, (nombre, precio, stock, categoria))

        conexion.commit()
        print("Producto registrado correctamente.")

    except mysql.connector.Error:
        conexion.rollback()
        print("No se pudo registrar el producto.")

    finally:
        cursor.close()
        conexion.close()


def actualizar_stock():
    codigo = int(input("ID del producto: "))
    cantidad = int(input("Nuevo stock: "))

    if cantidad < 0:
        print("El stock no puede ser negativo.")
        return

    conexion = conectar()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            UPDATE productos
            SET stock = %s
            WHERE id_producto = %s
        """, (cantidad, codigo))

        if cursor.rowcount == 0:
            print("No se modifico ningun producto.")
        else:
            conexion.commit()
            print("Stock actualizado correctamente.")

    finally:
        cursor.close()
        conexion.close()


def menu():
    while True:
        print("\n===== SISTEMA DE INVENTARIO =====")
        print("1. Listar productos")
        print("2. Buscar producto")
        print("3. Registrar producto")
        print("4. Actualizar stock")
        print("5. Salir")

        opcion = input("Seleccione una opcion: ")

        try:
            if opcion == "1":
                listar_productos()

            elif opcion == "2":
                buscar_producto()

            elif opcion == "3":
                registrar_producto()

            elif opcion == "4":
                actualizar_stock()

            elif opcion == "5":
                print("Programa finalizado.")
                break

            else:
                print("Opcion incorrecta.")

        except (ValueError, mysql.connector.Error) as error:
            print("No se pudo completar la operacion:", error)

if __name__ == "__main__":
    menu()