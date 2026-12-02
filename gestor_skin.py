def crear_skin(id, nombre, rareza):
    skin = {
        "id": id,
        "nombre": nombre,
        "rareza": rareza,
        "precios": [],
        "estilos": []
    }

    print("Skin creada:")
    print("ID:", id)
    print("Nombre:", nombre)
    print("Rareza:", rareza)

    return skin


def listar_skins(lista):
    if len(lista) == 0:
        print("No hay skins cargadas")
    else:
        for skin in lista:
            mostrar_diccionario(skin)


def listar_nombres(lista):
    if len(lista) == 0:
        print("No hay skins cargadas")
    else:
        i = 0
        while i < len(lista):
            print("ID:", i, "-", lista[i]["nombre"])
            i = i + 1


def mostrar_diccionario(dic):
    print("--------------------")
    print("ID:", dic["id"])
    print("Nombre:", dic["nombre"])
    print("Rareza:", dic["rareza"])

    if len(dic["precios"]) == 0:
        print("Precios: No tiene precios")
    else:
        print("Precios:", dic["precios"])

    if len(dic["estilos"]) == 0:
        print("Estilos: No tiene estilos")
    else:
        print("Estilos:", dic["estilos"])

    print("--------------------")


def calcularPromedioLista(lista):
    if len(lista) == 0:
        print("La skin no tiene precios")
        return 0

    suma = 0

    for precio in lista:
        suma = suma + precio

    promedio = suma / len(lista)

    return promedio
