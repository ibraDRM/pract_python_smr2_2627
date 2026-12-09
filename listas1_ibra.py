numeros=[]

for y in range(4):
    num = float(input("Introduce un número: "))
    numeros.append(num)

numeros.sort(reverse=False)
print(numeros)

numeros.sort(reverse=True)
print(numeros)