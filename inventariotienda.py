from funciones import *
inventario = []


opcion = "0"

#SIEMPRE Y CUANDO OPCION != 4 HARA LO SIGUIENTE
while opcion != "4":
    print("\n=========== M1S2 =========")
    print("----1. Agregar producto-----")
    print("---2. Mostrar inventario----")
    print("--3. Calcular estadísticas--")
    print("----------4. Salir----------")
   
    opcion = input("Elige una opción (1-4): ")
   
    if opcion == "1":
        agregar_producto(inventario)
       
    elif opcion == "2":
        mostrar_inventario(inventario)
           
    elif opcion == "3":
        calcular_estadisticas(inventario)

           
    elif opcion == "4":
        print("\nCerrando el sistema...")
       
    else:
        print("\nError: Opción inválida. Intenta de nuevo con un número del 1 - 4.")
