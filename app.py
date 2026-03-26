from servicio import *
from archivos import *

inventario = []
opcion = "0"

while opcion != "9":
    print("\n========= INVENTARIO =========")
    print("1. Agregar producto")
    print("2. Mostrar inventario")
    print("3. Buscar producto")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Estadísticas")
    print("7. Guardar CSV")
    print("8. Cargar CSV")
    print("9. Salir")
    print("==============================")

    opcion = input("Elige una opción (1-9): ")

    if opcion == "1":
        # Agregar producto
        nombre = input("Nombre del producto: ")

        try:
            precio = float(input("Precio: "))
            cantidad = int(input("Cantidad: "))
            if precio < 0 or cantidad < 0:
                print("\nError: el precio y cantidad no pueden ser negativos.")
            else:
                agregar_producto(inventario, nombre, precio, cantidad)
        except ValueError:
            print("\nError: el precio debe ser número decimal y la cantidad entera.")

    elif opcion == "2":
        mostrar_inventario(inventario)

    elif opcion == "3":
        nombre = input("Nombre del producto a buscar: ")
        resultado = buscar_producto(inventario, nombre)

        if resultado != None:
            print("\nProducto encontrado:")
            print("Nombre:", resultado["nombre"])
            print("Precio: $", resultado["precio"])
            print("Cantidad:", resultado["cantidad"])
        else:
            print("\nNo se encontró ese producto.")

    elif opcion == "4":
        # Actualizar producto
        nombre = input("Nombre del producto a actualizar: ")
        resultado = buscar_producto(inventario, nombre)

        if resultado != None:
            print("Deja en blanco lo que no quieras cambiar.")

            try:
                nuevo_precio = input("Nuevo precio (actual: $" + str(resultado["precio"]) + "): ")
                nueva_cantidad = input("Nueva cantidad (actual: " + str(resultado["cantidad"]) + "): ")

                if nuevo_precio != "":
                    nuevo_precio = float(nuevo_precio)
                else:
                    nuevo_precio = None

                if nueva_cantidad != "":
                    nueva_cantidad = int(nueva_cantidad)
                else:
                    nueva_cantidad = None

                actualizar_producto(inventario, nombre, nuevo_precio, nueva_cantidad)
                print("\n[+] Producto actualizado con éxito.")
            except ValueError:
                print("\nError: ingresa valores numéricos válidos.")
        else:
            print("\nNo se encontró ese producto.")

    elif opcion == "5":
        # Eliminar producto
        nombre = input("Nombre del producto a eliminar: ")
        resultado = eliminar_producto(inventario, nombre)

        if resultado == True:
            print("\n[+] Producto eliminado con éxito.")
        else:
            print("\nNo se encontró ese producto.")

    elif opcion == "6":
        # Estadísticas
        stats = calcular_estadisticas(inventario)

        if stats != None:
            print("\n--- ESTADÍSTICAS ---")
            print("Unidades totales:", stats["unidades_totales"])
            print("Valor total del inventario: $", stats["valor_total"])
            print("Producto más caro:", stats["producto_mas_caro"]["nombre"],
                "- $", stats["producto_mas_caro"]["precio"])
            print("Mayor stock:", stats["producto_mayor_stock"]["nombre"],
                "-", stats["producto_mayor_stock"]["cantidad"], "unidades")
            print("--------------------")

    elif opcion == "7":
        # Guardar CSV
        if len(inventario) == 0:
            print("\nNo hay productos para guardar.")
        else:
            ruta = input("Ingresa el nombre del archivo (ej: inventario.csv): ")
            guardar_csv(inventario, ruta)

    elif opcion == "8":
        ruta = input("Ingresa el nombre del archivo a cargar: ")
        productos_cargados = cargar_csv(ruta)

        if productos_cargados != None and len(productos_cargados) > 0:
            decision = input("\n¿Sobrescribir inventario actual? (S/N): ").upper()

            if decision == "S":
                # Reemplaza todo el inventario
                inventario.clear()
                for producto in productos_cargados:
                    inventario.append(producto)
                print("\n[+] Inventario reemplazado con éxito.")

            else:
                # Fusiona por nombre
                print("\nPolítica de fusión: si el producto ya existe,")
                print("se suma la cantidad y se actualiza el precio.")
                fusionados = 0
                agregados = 0

                for producto_nuevo in productos_cargados:
                    existe = buscar_producto(inventario, producto_nuevo["nombre"])

                    if existe != None:
                        # Ya existe: suma cantidad y actualiza precio
                        existe["cantidad"] = existe["cantidad"] + producto_nuevo["cantidad"]
                        existe["precio"] = producto_nuevo["precio"]
                        fusionados = fusionados + 1
                    else:
                        # No existe: lo agrega
                        inventario.append(producto_nuevo)
                        agregados = agregados + 1

                print("\n[+] Fusión completada.")
                print("Productos nuevos agregados:", agregados)
                print("Productos existentes actualizados:", fusionados)

    elif opcion == "9":
        print("\nCerrando el sistema...")

    else:
        print("\nOpción inválida. Elige un número del 1 al 9.")