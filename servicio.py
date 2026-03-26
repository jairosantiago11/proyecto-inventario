def agregar_producto(inventario, nombre, precio, cantidad):
    """
    Agrega un producto nuevo al inventario.

    Parámetros:
        inventario (list): la lista de productos
        nombre (str): nombre del producto
        precio (float): precio del producto
        cantidad (int): unidades disponibles

    Retorna:
        None
    """
    producto = {"nombre": nombre, "precio": precio, "cantidad": cantidad}
    inventario.append(producto)
    print("\n[+] Producto agregado con éxito.")


def mostrar_inventario(inventario):
    """
    Muestra todos los productos del inventario en pantalla.

    Parámetros:
        inventario (list): la lista de productos

    Retorna:
        None
    """
    if len(inventario) == 0:
        print("\nEl inventario está vacío.")
    else:
        print("\n--- INVENTARIO ACTUAL ---")
        for producto in inventario:
            print("Nombre:", producto["nombre"],
                "| Precio: $", producto["precio"],
                "| Cantidad:", producto["cantidad"])
        print("-------------------------")


def buscar_producto(inventario, nombre):
    """
    Busca un producto en el inventario por su nombre.

    Parámetros:
        inventario (list): la lista de productos
        nombre (str): nombre del producto a buscar

    Retorna:
        el producto encontrado, o None si no existe
    """
    for producto in inventario:
        if producto["nombre"].lower() == nombre.lower():
            return producto   # entrega el diccionario completo
    return None               # no lo encontró


def actualizar_producto(inventario, nombre, nuevo_precio=None, nueva_cantidad=None):
    """
    Actualiza el precio y/o cantidad de un producto existente.

    Parámetros:
        inventario (list): la lista de productos
        nombre (str): nombre del producto a actualizar
        nuevo_precio (float): nuevo precio, o None si no se cambia
        nueva_cantidad (int): nueva cantidad, o None si no se cambia

    Retorna:
        bool: True si actualizó, False si no encontró el producto
    """
    for producto in inventario:
        if producto["nombre"].lower() == nombre.lower():
            if nuevo_precio != None:       # solo cambia si le pasaron un valor
                producto["precio"] = nuevo_precio
            if nueva_cantidad != None:     # solo cambia si le pasaron un valor
                producto["cantidad"] = nueva_cantidad
            return True
    return False


def eliminar_producto(inventario, nombre):
    """
    Elimina un producto del inventario por su nombre.

    Parámetros:
        inventario (list): la lista de productos
        nombre (str): nombre del producto a eliminar

    Retorna:
        bool: True si lo eliminó, False si no lo encontró
    """
    for producto in inventario:
        if producto["nombre"].lower() == nombre.lower():
            inventario.remove(producto)
            return True
    return False


def calcular_estadisticas(inventario):
    if len(inventario) == 0:
        print("\nNo hay productos para calcular estadísticas.")
        return None

    # Inicializamos nuestras variables de control
    unidades_totales = 0
    valor_total = 0
    
    # Usamos el primer producto como referencia inicial para comparar
    producto_mas_caro = inventario[0]
    producto_mayor_stock = inventario[0]

    print("\n--- SUBTOTAL POR PRODUCTO ---")
    
    for producto in inventario:
        subtotal_actual = producto["precio"] * producto["cantidad"]
        
        unidades_totales += producto["cantidad"]
        valor_total += subtotal_actual
        
        print(f"  - {producto['nombre']}: ${subtotal_actual}")

        if producto["precio"] > producto_mas_caro["precio"]:
            producto_mas_caro = producto

        if producto["cantidad"] > producto_mayor_stock["cantidad"]:
            producto_mayor_stock = producto

    return {
        "unidades_totales": unidades_totales,
        "valor_total": valor_total,
        "producto_mas_caro": producto_mas_caro,
        "producto_mayor_stock": producto_mayor_stock
    }