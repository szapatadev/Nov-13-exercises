#Funciones
def mostrarProducto():
    contador = 0
    listaProductos = list(producto.keys())
    listaCantidad = list(producto.values())
    for i in range(len(producto)):
        print(f"{listaProductos[contador]} = {listaCantidad[contador]}")
        contador += 1

#Pedir información inicial al usuario
print("1: Registrar producto - 2: Mostrar inventario - 3: Actualizar - 4: Eliminar producto")
print("Para salir escribe 'Exit'")
programa = input("Que quieres hacer? ")

#Variables
producto = {}


while programa != "Exit":
    #Opción 1 (Registrar uno o varios nuevos productos)
    if programa == "1":
        repeticiones = int(input("Cuantos productos quieres ingresar: "))
        while repeticiones != 0:
         n = input("Ingresa el nombre del producto: ")
         producto[n] = int(input("Ingresa la cantidad existente del producto: "))
         print("Producto ingresado correctamente\n  ")
         repeticiones -= 1

    #Opción 2 (Mostrat todos los producto registrados)
    elif programa == "2":
        mostrarProducto()
        print("\n")

    #Opción 3 (Modificar la cantidad de un producto)    
    elif programa == "3":
        mostrarProducto()
        productoModificar = input("Cual producto quieres modificar (Nombre) ")
        if productoModificar  in producto:
         cantidadModificar = int(input("Cuantos tienes en este momento? "))
         producto[productoModificar] = cantidadModificar
         mostrarProducto()
        print(f"valor modificado \n")

    #Opción 3 (Eliminar un producto)
    elif programa == "4":
        mostrarProducto()
        productoEliminar = input("Cual producto quieres eliminar (Nombre) ")
        if productoModificar  in producto:
         del producto[productoEliminar]
         mostrarProducto()
        print(f"Producto eliminado \n")


    else:
        print("Opcion no valida")
    programa = input("Que quieres hacer? ")