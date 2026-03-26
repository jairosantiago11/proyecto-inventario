def cargar_csv(ruta):
    """
    Carga productos desde un archivo CSV.

    Parámetros:
        ruta (str): ruta del archivo CSV a cargar

    Retorna:
        list: lista de productos válidos, o None si hubo error
    """
    productos = []
    filas_invalidas = 0

    try:
        with open(ruta, "r") as archivo:
            lineas = archivo.readlines()  # lee todas las líneas de una vez

            encabezado = lineas[0].strip()
            if encabezado != "nombre,precio,cantidad":
                print("\nError: el archivo no tiene el formato correcto.")
                print("El encabezado debe ser: nombre,precio,cantidad")
                return None

            # Procesar cada línea desde la segunda (saltamos el encabezado)
            for linea in lineas[1:]:
                linea = linea.strip()

                # Ignorar líneas vacías
                if linea == "":
                    continue

                partes = linea.split(",")

                # Validar que tenga exactamente 3 columnas
                if len(partes) != 3:
                    filas_invalidas = filas_invalidas + 1
                    continue

                try:
                    nombre = partes[0]
                    precio = float(partes[1])
                    cantidad = int(partes[2])

                    # Validar que no sean negativos
                    if precio < 0 or cantidad < 0:
                        filas_invalidas = filas_invalidas + 1
                        continue

                    productos.append({"nombre": nombre, "precio": precio, "cantidad": cantidad})

                except ValueError:
                    filas_invalidas = filas_invalidas + 1
                    continue

    except FileNotFoundError:
        print("\nError: no se encontró el archivo:", ruta)
        return None
    except UnicodeDecodeError:
        print("\nError: el archivo tiene caracteres no válidos.")
        return None
    except Exception as error:
        print("\nError inesperado:", error)
        return None

    # Reporte final
    print("\nProductos cargados:", len(productos))
    if filas_invalidas > 0:
        print("Filas inválidas omitidas:", filas_invalidas)

    return productos


def guardar_csv(inventario, ruta, incluir_header=True):
    """
    Guarda el inventario en un archivo CSV.

    Parámetros:
        inventario (list): la lista de productos
        ruta (str): ruta donde se guardará el archivo
        incluir_header (bool): si True, escribe la línea de encabezado

    Retorna:
        None
    """
    # Validar que el inventario no esté vacío
    if len(inventario) == 0:
        print("\nNo se puede guardar: el inventario está vacío.")
        return

    try:
        with open(ruta, "w") as archivo:

            # Escribir encabezado
            if incluir_header:
                archivo.write("nombre,precio,cantidad\n")

            # Escribir cada producto como una línea CSV
            for producto in inventario:
                linea = f"{producto['nombre']},{producto['precio']},{producto['cantidad']}\n"
                archivo.write(linea)

        print("\n[+] Inventario guardado en:", ruta)

    except Exception as error:
        print("\nError al guardar el archivo:", error)