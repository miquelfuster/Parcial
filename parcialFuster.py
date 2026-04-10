# He utilizado diccionarios y listas porque me parecen la estructura más adecuada
# para representar el almacén de forma clara y sencilla.
# El diccionario principal permite organizar los productos por estanterías,
# y dentro de cada estantería una lista de diccionarios guarda la información
# de cada producto, como su nombre, cantidad y precio.
# Además, esta técnica facilita realizar las operaciones que pide el enunciado:
# agregar productos, retirarlos, buscarlos, mostrar el estado del almacén
# y transferirlos entre estanterías.

import json


# FUNCIONES AUXILIARES

# Carga los datos del almacén desde el archivo JSON.
def cargar_almacen(ruta):
    try:
        # Se abre el archivo en modo lectura y se convierte su contenido a diccionario
        with open(ruta, "r", encoding="utf-8") as archivo:
            almacen = json.load(archivo)
        return almacen
    except FileNotFoundError:
        print("Error: no se ha encontrado el archivo del almacén.")
        return {}
    except json.JSONDecodeError:
        print("Error: el archivo JSON no tiene un formato válido.")
        return {}


# Guarda en el archivo los cambios realizados en el almacén.
def guardar_almacen(ruta, almacen):
    try:
        # Se abre el archivo en modo escritura para guardar el estado actualizado
        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(almacen, archivo, indent=4, ensure_ascii=False)
    except:
        print("Error al guardar el archivo del almacén.")


# Pide al usuario un número entero positivo y lo valida.
def pedir_entero_positivo(mensaje):
    while True:
        try:
            numero = int(input(mensaje))
            if numero > 0:
                return numero
            else:
                print("Error: debes introducir un número entero mayor que 0.")
        except ValueError:
            print("Error: debes introducir un número entero válido.")


# Pide al usuario un número real positivo y lo valida.
def pedir_real_positivo(mensaje):
    while True:
        try:
            numero = float(input(mensaje))
            # Solo se acepta el número si es válido y mayor que 0
            if numero > 0:
                return numero
            else:
                print("Error: debes introducir un número mayor que 0.")
        except ValueError:
            print("Error: debes introducir un número válido.")


# TAREAS

# 1. Función que permita agregar nuevos productos al almacén.
def agregar_producto(almacen, nombre, cantidad, precio, estanteria):
    if cantidad <= 0 or precio <= 0:
        print("Error: la cantidad y el precio deben ser mayores que 0.")
        return

    if estanteria not in almacen:
        almacen[estanteria] = []

    for producto in almacen[estanteria]:
        if producto["nombre"].lower() == nombre.lower():
            producto["cantidad"] += cantidad
            producto["precio"] = precio
            print("El producto ya existía en esa estantería. Se ha actualizado correctamente.")
            return

    nuevo_producto = {
        "nombre": nombre,
        "cantidad": cantidad,
        "precio": precio
    }

    almacen[estanteria].append(nuevo_producto)
    print("Producto agregado correctamente al almacén.")


# 2. Función que permita retirar productos del almacén
def retirar_producto(almacen, nombre, cantidad_retirar):
    if cantidad_retirar <= 0:
        print("Error: la cantidad a retirar debe ser mayor que 0.")
        return

    for estanteria in almacen:
        for producto in almacen[estanteria]:
            if producto["nombre"].lower() == nombre.lower():
                if producto["cantidad"] >= cantidad_retirar:
                    producto["cantidad"] -= cantidad_retirar
                    print("Operación realizada correctamente. Producto retirado del almacén.")

                    if producto["cantidad"] == 0:
                        almacen[estanteria].remove(producto)
                        print("El producto ha quedado a 0 y se ha eliminado de la estantería.")
                    return
                else:
                    print("Error: la cantidad a retirar es mayor que la disponible.")
                    return

    print("Error: el producto no se encuentra en el almacén.")


# 3. Función que recorra todas las estanterías para buscar un producto específico
def buscar_producto(almacen, nombre):
    encontrado = False

    for estanteria in almacen:
        for producto in almacen[estanteria]:
            if producto["nombre"].lower() == nombre.lower():
                print("Producto encontrado:")
                print("Nombre:", producto["nombre"])
                print("Cantidad disponible:", producto["cantidad"])
                print("Ubicación:", estanteria)
                print()
                encontrado = True

    if not encontrado:
        print("El producto no se encuentra en ninguna estantería del almacén.")


# 4. Función que recorra todas las estanterías y muestre el estado del almacén
def mostrar_estado_almacen(almacen):
    valor_total_almacen = 0

    print("\nESTADO DEL ALMACÉN")

    for estanteria in almacen:
        print("\n" + estanteria)

        total_unidades = 0
        for producto in almacen[estanteria]:
            total_unidades += producto["cantidad"]

        print("Cantidad total de unidades en esta estantería:", total_unidades)

        if len(almacen[estanteria]) == 0:
            print("Estantería vacía.")
        else:
            for producto in almacen[estanteria]:
                valor_producto = producto["cantidad"] * producto["precio"]
                valor_total_almacen += valor_producto

                print("Nombre:", producto["nombre"])
                print("Cantidad total:", producto["cantidad"])
                print("Precio:", producto["precio"])
                print("Valor de este producto:", round(valor_producto, 2))
                print()

    print("Valor total almacenado en el almacén:", round(valor_total_almacen, 2), "€")


# 5. Función para transferir productos de una estantería a otra
def transferir_producto(almacen, nombre, cantidad, estanteria_origen, estanteria_destino):
    if cantidad <= 0:
        print("Error: la cantidad a transferir debe ser mayor que 0.")
        return

    if estanteria_origen == estanteria_destino:
        print("Error: la estantería de origen y destino no pueden ser la misma.")
        return

    if estanteria_origen not in almacen:
        print("Error: la estantería de origen no existe.")
        return

    if estanteria_destino not in almacen:
        almacen[estanteria_destino] = []

    producto_origen = None

    for producto in almacen[estanteria_origen]:
        if producto["nombre"].lower() == nombre.lower():
            producto_origen = producto
            break

    if producto_origen is None:
        print("Error: el producto no se encuentra en la estantería de origen.")
        return

    if producto_origen["cantidad"] < cantidad:
        print("Error: no hay suficiente cantidad para realizar la transferencia.")
        return

    producto_origen["cantidad"] -= cantidad
    precio_producto = producto_origen["precio"]

    for producto in almacen[estanteria_destino]:
        if producto["nombre"].lower() == nombre.lower():
            producto["cantidad"] += cantidad
            print("Transferencia realizada correctamente.")

            if producto_origen["cantidad"] == 0:
                almacen[estanteria_origen].remove(producto_origen)
            return

    nuevo_producto = {
        "nombre": nombre,
        "cantidad": cantidad,
        "precio": precio_producto
    }

    almacen[estanteria_destino].append(nuevo_producto)

    if producto_origen["cantidad"] == 0:
        almacen[estanteria_origen].remove(producto_origen)

    print("Transferencia realizada correctamente.")


# MENÚ
def mostrar_menu():
    print("\nMENÚ")
    print("1. Agregar producto")
    print("2. Retirar producto")
    print("3. Buscar producto")
    print("4. Mostrar estado del almacén")
    print("5. Transferir producto")
    print("6. Salir")


# MAIN
def main():
    ruta = "productos_almacen_volumen.json"
    almacen = cargar_almacen(ruta)

    opcion = 0

    while opcion != 6:
        mostrar_menu()

        # Se valida que la opción del menú sea un número
        try:
            opcion = int(input("Introduce una opción: "))
        except ValueError:
            print("Error: debes introducir un número.")
            continue

        if opcion == 1:
            nombre = input("Introduce el nombre del producto: ")
            cantidad = pedir_entero_positivo("Introduce la cantidad: ")
            precio = pedir_real_positivo("Introduce el precio: ")
            estanteria = input("Introduce la estantería: ")

            agregar_producto(almacen, nombre, cantidad, precio, estanteria)

        elif opcion == 2:
            nombre = input("Introduce el nombre del producto a retirar: ")
            cantidad = pedir_entero_positivo("Introduce la cantidad a retirar: ")

            retirar_producto(almacen, nombre, cantidad)

        elif opcion == 3:
            nombre = input("Introduce el nombre del producto a buscar: ")

            buscar_producto(almacen, nombre)

        elif opcion == 4:
            mostrar_estado_almacen(almacen)

        elif opcion == 5:
            nombre = input("Introduce el nombre del producto: ")
            cantidad = pedir_entero_positivo("Introduce la cantidad a transferir: ")
            origen = input("Introduce la estantería de origen: ")
            destino = input("Introduce la estantería de destino: ")

            transferir_producto(almacen, nombre, cantidad, origen, destino)

        elif opcion == 6:
            guardar_almacen(ruta, almacen)
            print("Cambios guardados. Fin del programa.")

        else:
            print("Opción no válida.")


main()