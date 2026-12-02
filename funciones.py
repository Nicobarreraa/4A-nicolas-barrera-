def ver_notas(lista):
    if lista == []:
        print("No hay notas para mostrar.")
    else:
        for nota in lista:
            print(nota)


def calcular_promedio(notas):
    suma = 0
    for nota in notas:
        suma = suma + nota
    return suma / len(notas)


def buscar_nota_mayor(notas):
    mayor = notas[0]
    for nota in notas:
        if nota > mayor:
            mayor = nota
    return mayor


def calcular_media(notas):
    ordenada = []
    for nota in notas:
        ordenada.append(nota)

    i = 0
    while i < len(ordenada) - 1:
        j = 0
        while j < len(ordenada) - 1 - i:
            if ordenada[j] > ordenada[j + 1]:
                aux = ordenada[j]
                ordenada[j] = ordenada[j + 1]
                ordenada[j + 1] = aux
            j = j + 1
        i = i + 1

    medio = len(ordenada) // 2
    if len(ordenada) % 2 == 1:
        return ordenada[medio]
    else:
        return (ordenada[medio - 1] + ordenada[medio]) / 2


def obtener_impares(notas):
    impares = []
    for nota in notas:
        if nota % 2 == 1:
            impares.append(nota)
    return impares
