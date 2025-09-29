#Ejercicio menu de opciones

def mostrar_menu():
    print("Menu de opciones:")
    print("Digite la letra A para actualizar el sistema")
    print("Digite la letra B para eliminar catalogo")
    print("Digite la letra C para crear productos")
    print("Digite la letra D para salir del programa")

def seleccionar_opcion():
    opcion = input("Seleccione una opcion (A, B, C, D): ")
    return opcion

def ejecutar_opcion():
    while True:
        mostrar_menu()
        opcion = seleccionar_opcion()
        if opcion == "A":
            print("El sistema se ha actualizado")
        elif opcion == "B":
            print("El catalogo ha sido eliminado")
        elif opcion == "C":
            print("Se han creado nuevos productos")
        elif opcion == "D":
            print("Saliendo del programa...")
            break
        else:
            print("Opcion no valida, por favor intente de nuevo.")
        
ejecutar_opcion()

