contactos = {}

while True:
    print("\n--- AGENDA DE CONTACTOS ---")
    print("1. Añadir contacto")
    print("2. Buscar contacto")
    print("3. Borrar contacto")
    print("4. Mostrar contactos")
    print("5. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        nombre = input("Introduce el nombre: ")
        telefono = input("Introduce el teléfono: ")
        contactos[nombre] = telefono

    elif opcion == "2":
        nombre = input("¿Qué contacto quieres buscar? ")
        if nombre in contactos:
            print("Teléfono:", contactos[nombre])
        else:
            print("Contacto no encontrado")

    elif opcion == "3":
        nombre = input("¿Qué contacto quieres borrar? ")
        if nombre in contactos:
            del contactos[nombre]
            print("Contacto eliminado")
        else:
            print("Contacto no encontrado")

    elif opcion == "4":
        for nombre, telefono in contactos.items():
            print(nombre, telefono)

    elif opcion == "5":
        break

    else:
        print("Opción incorrecta")