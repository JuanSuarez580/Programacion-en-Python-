#Funcion pedir numero y clasificarlo en par o impar        
def pedir_numero():
    while True:
        numero = int(input("Ingrese un número diferente de cero: "))
        if numero == 0:
            print("El número no puede ser cero. Intente de nuevo.")
        else:
            return numero
        
def es_par(numero):
    return numero % 2 == 0

def mostrar_resultado(numero):
    if es_par(numero):
        print("El número es par.")
    else:
        print("El número es impar.")

numero = pedir_numero()
mostrar_resultado(numero)