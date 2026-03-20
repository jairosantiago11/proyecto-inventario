def agregar_producto(inventario):
    nombre = input("Ingresa el nombre del producto: ")
    precio = float(input("Ingresa el precio del producto: "))
    cantidad = int(input("Ingresa la cantidad en stock: "))
       
    producto = {"nombre": nombre, "precio": precio, "cantidad": cantidad}
    inventario.append(producto)
    print("\n[+] Producto agregado con éxito.")

def mostrar_inventario(inventario):
    if len(inventario) == 0:
            print("\n El inventario se encuentra vacío. Debes agregar productos primero.")
    else:
        print("\n--- INVENTARIO ACTUAL ---")
        for producto in inventario:
                print("Producto:", producto["nombre"], "| Precio:", producto["precio"], "| Cantidad:", producto["cantidad"])
        print("-------------------------")

def calcular_estadisticas(inventario):
        if len(inventario) == 0:
            print("\n No hay productos para calcular estadísticas.")
        else:
            valor_total = 0
            total_productos = 0
           
        for producto in inventario:
            valor_total = valor_total + (producto["precio"] * producto["cantidad"])
            total_productos = total_productos + producto["cantidad"]
               
            print("\n--- ESTADÍSTICAS ---")
            print("Valor total del inventario: $", valor_total)
            print("Cantidad total de productos:", total_productos)
            print("--------------------")