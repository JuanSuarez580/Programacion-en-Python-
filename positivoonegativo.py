#Funcion pedir numero y clasificarlo
def tomar_numero():
    numero = int(input("Escriba un numero:"))
    return numero
numeros = tomar_numero()
if numeros > 0:
    print("El numero es positivo")
elif numeros < 0:
    print("El numero es negativo") 
else:
    print("El numero es neutro")