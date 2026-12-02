def mostrar_diccionario(dic):
    print("Legajo:", dic["legajo"])
    print("Nombre:", dic["nombre"])
    print("Curso:", dic["curso"])
    if dic["notas"] == []:
        print("Notas: sin notas cargadas")
    else:
        print("Notas:", dic["notas"])
    if dic["materias"] == []:
        print("Materias: sin materias cargadas")
    else:
        print("Materias:", dic["materias"])
    print("-----------------------")


def crear_estudiante(legajo, nombre, curso):
    estudiante = {
        "legajo": legajo,
        "nombre": nombre,
        "curso": curso,
        "notas": [],
        "materias": []
    }
    print("Estudiante creado:")
    mostrar_diccionario(estudiante)
    return estudiante


def listar_estudiantes(lista):
    if lista == []:
        print("Advertencia: no hay estudiantes cargados.")
    else:
        for estudiante in lista:
            mostrar_diccionario(estudiante)


def listar_nombres(lista):
    id = 0
    for estudiante in lista:
        print(id, "-", estudiante["nombre"])
        id = id + 1


def calcularPromedioLista(lista):
    if lista == []:
        print("El estudiante no tiene notas.")
        return 0
    suma = 0
    cantidad = 0
    for nota in lista:
        suma = suma + nota
        cantidad = cantidad + 1
    return suma / cantidad
