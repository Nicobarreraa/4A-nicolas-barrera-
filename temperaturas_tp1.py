temperaturas = []
opcion = 0

while opcion != 8:
    print()
    print("===== MENÚ DE TEMPERATURAS =====")
    print("1. Agregar temperaturas")
    print("2. Ver temperaturas")
    print("3. Calcular promedio")
    print("4. Buscar mayor")
    print("5. Buscar menor")
    print("6. Contar temperatura (cantidad de repeticiones)")
    print("7. Ordenar temperaturas (Método Burbuja)")
    print("8. Salir")
    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        cantidad = int(input("¿Cuántas temperaturas desea agregar? "))
        contador = 0
        while contador < cantidad:
            t = float(input("Temperatura: "))
            temperaturas.append(t)
            contador = contador + 1

    elif opcion == 2:
        if len(temperaturas) == 0:
            print("No hay temperaturas cargadas.")
        else:
            print("Temperaturas:", temperaturas)

    elif opcion == 3:
        if len(temperaturas) == 0:
            print("No hay temperaturas cargadas.")
        else:
            suma = 0
            for t in temperaturas:
                suma = suma + t
            print("Promedio:", suma / len(temperaturas))

    elif opcion == 4:
        if len(temperaturas) == 0:
            print("No hay temperaturas cargadas.")
        else:
            mayor = temperaturas[0]
            for t in temperaturas:
                if t > mayor:
                    mayor = t
            print("Temperatura mayor:", mayor)

    elif opcion == 5:
        if len(temperaturas) == 0:
            print("No hay temperaturas cargadas.")
        else:
            menor = temperaturas[0]
            for t in temperaturas:
                if t < menor:
                    menor = t
            print("Temperatura menor:", menor)

    elif opcion == 6:
        if len(temperaturas) == 0:
            print("No hay temperaturas cargadas.")
        else:
            buscada = float(input("¿Qué temperatura desea contar? "))
            veces = 0
            for t in temperaturas:
                if t == buscada:
                    veces = veces + 1
            print("La temperatura", buscada, "se repite", veces, "vez/veces.")

    elif opcion == 7:
        if len(temperaturas) == 0:
            print("No hay temperaturas cargadas.")
        else:
            i = 0
            while i < len(temperaturas) - 1:
                j = 0
                while j < len(temperaturas) - 1 - i:
                    if temperaturas[j] > temperaturas[j + 1]:
                        aux = temperaturas[j]
                        temperaturas[j] = temperaturas[j + 1]
                        temperaturas[j + 1] = aux
                    j = j + 1
                i = i + 1
            print("Temperaturas ordenadas:", temperaturas)

    elif opcion == 8:
        print("¡Hasta luego!")

    else:
        print("Opción inválida.")
