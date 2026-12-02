from funciones import *

notas = []
opcion = 0

while opcion != 7:
    print()
    print("=== SISTEMA DE GESTIÓN DE NOTAS ===")
    print("1. Agregar nota")
    print("2. Ver notas")
    print("3. Calcular promedio")
    print("4. Buscar nota mayor")
    print("5. Calcular media")
    print("6. Ver solamente notas impares")
    print("7. Salir")
    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        nota = int(input("Ingrese la nota: "))
        notas.append(nota)

    elif opcion == 2:
        ver_notas(notas)

    elif opcion == 3:
        if notas == []:
            print("No hay notas.")
        else:
            print("Promedio:", calcular_promedio(notas))

    elif opcion == 4:
        if notas == []:
            print("No hay notas.")
        else:
            print("Nota mayor:", buscar_nota_mayor(notas))

    elif opcion == 5:
        if notas == []:
            print("No hay notas.")
        else:
            print("Media:", calcular_media(notas))

    elif opcion == 6:
        ver_notas(obtener_impares(notas))

    elif opcion == 7:
        print("Chau")

    else:
        print("Opción inválida.")
