for c in range(1, 202):
    resultado = ""

    if c % 3 == 0:
        resultado += "pin"
    if c % 5 == 0:
        resultado += "pon"

    print(resultado if resultado else c)

## La IA ha optimizado el código sustituyendo los dos bucles originales por uno solo (for).
# También ha eliminado las condiciones repetidas utilizando dos if independientes.
# Se utiliza una variable llamada resultado para ir añadiendo "pin" o "pon"
# dependiendo de si el número es divisible entre 3 o 5.
# Así conseguimos el mismo resultado con menos código y de forma más sencilla.