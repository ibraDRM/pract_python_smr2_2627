numeros = [2, 5, 8, 5, 10, 5, 3]

buscar = int(input("¿Qué número quieres buscar? "))

contador = 0

for posicion, valor in enumerate(numeros):
    if valor == buscar:
        contador = contador + 1
        print("Posición:", posicion)

print("El número aparece", contador, "veces")