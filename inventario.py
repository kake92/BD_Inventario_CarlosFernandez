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
    cantidad = float(input("Nuevo stock: "))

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
            listar_productos()
    finally:
        cursor.close()
        conexion.close()

def consultar_stock_menora10():
    conexion = conectar()
    cursor = conexion.cursor()

    try:
        cursor.execute("""SELECT nombre, stock FROM productos WHERE stock < 10""")
        for producto in cursor.fetchall():
            print(
                "Nombre del producto: ",producto[0],
                "Stock: ",producto[1],
            )
    finally:
        cursor.close()
        conexion.close()

def actualizar_precios():
    codigo = int(input("ID del producto: "))
    precio = float(input("Ingrese el nuevo precio del producto: "))

    if precio < 0:
        print("El precio no puede ser negativo")
        return

    conexion = conectar()
    cursor = conexion.cursor()

    try:
        cursor.execute("""UPDATE productos SET precio = %s WHERE id_producto = %s""",(precio,codigo))

        if cursor.rowcount == 0:
            print("No se actualizo el precio del producto")
        else:
            conexion.commit()
            print("Precio actualizado correctamente")
            listar_productos() #Se muestra el listado de los productos con los precios actualizados
    finally:
        cursor.close()
        conexion.close()        

def agregar_Categoria(): #Mejora 1
    categoria = int(input("Ingrese la categoria: "))
    nombre = input("Ingrese el nombre de la categoria: ")
    if categoria < 0 and nombre is None:
        print("Datos incorrectos")

    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""INSERT INTO categorias (id_categoria, nombre) 
        VALUES(%s, %s)""",(categoria, nombre))
        conexion.commit()
        print("Categoría registrada correctamente")
    except mysql.connector.Error:
        conexion.rollback()
        print("No se pudo agregar la categoria")
    finally:
        cursor.close()
        conexion.close()

def listar_categorias(): #Mejora 2
    conexion = conectar()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            SELECT id_categoria, nombre FROM categorias ORDER BY id_categoria
        """)

        for categoria in cursor.fetchall():
            print(
                categoria[0],
                categoria[1]
            )
    finally:
        cursor.close()
        conexion.close()

def menu():
    while True:
        print("\n=====ABM DE PRODUCTOS VARIOS=====")
        print("1. Mostrar listado general de  productos")
        print("2. Buscar el producto solicitado")
        print("3. Agregar producto al listado")
        print("4. Actualizar stock")
        print("5. Agregar nueva categoría")
        print("6. Mostrar listado de categorias")
        print("7. Consultar productos con stock inferior a 10 unidades")
        print("8. Modificar el precio de un producto establecido")
        print("9. Salir")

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
                agregar_Categoria()
            elif opcion == "6":    
                listar_categorias()
            elif opcion == "7":
                consultar_stock_menora10()
            elif opcion == "8":
                actualizar_precios()
            elif opcion == "9":
                print("Fin del programa")       
                break
            else:
                print("Opcion incorrecta.")

        except (ValueError, mysql.connector.Error) as error:
            print("No se pudo completar la operacion:", error)


if __name__ == "__main__":
    menu()