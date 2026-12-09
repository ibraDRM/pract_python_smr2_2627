numeros = [2, 1, 6, 5, 7, 5, 8]

pares = []
impares = []

for x in numeros:
    if x % 2 == 0:
        pares.append(x)
    else:
        impares.append(x)
print("Numeros pares:", pares)
print("Numeros impares:", impares)
        