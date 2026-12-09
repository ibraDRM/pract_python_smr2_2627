alumnos = {
    "Ibra": 8,
    "Ahmed": 4,
    "Juan": 9,
    "Pedro": 3,
    "David": 7
}

notas = []

for nombre, nota in alumnos.items():
    notas.append(nota)

media = sum(notas) / len(notas)

print("Nota media:", media)

nota_maxima = 0

for nombre, nota in alumnos.items():
    if nota > nota_maxima:
        nota_maxima = nota
        mejor_alumno = nombre

print("Mejor alumno:", mejor_alumno)
print("Mejor nota:", nota_maxima)

print("Alumnos suspendidos:")

for nombre, nota in alumnos.items():
    if nota < 5:
        print(nombre)