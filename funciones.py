import random


def mostrar_personaje(personaje):
    print("--------------------")
    print("Nombre:", personaje["nombre"])
    print("Vida:", personaje["vida_actual"], "/", personaje["vida_maxima"])
    print("Fuerza:", personaje["fuerza"])
    print("Suerte:", personaje["suerte"])
    print("Monedas:", personaje["monedas"])
    print("Pociones:", personaje["pociones"])
    if personaje["arma"] == {}:
        print("Arma: Ninguna")
    else:
        print("Arma:", personaje["arma"]["nombre"])
    if personaje["armadura"] == {}:
        print("Armadura: Ninguna")
    else:
        print("Armadura:", personaje["armadura"]["nombre"])
    print("--------------------")


def crear_personaje(nombre):
    vida = random.randint(80, 120)
    nuevo = {
        "nombre": nombre,
        "vida_maxima": vida,
        "vida_actual": vida,
        "fuerza": random.randint(5, 10),
        "suerte": random.randint(10, 30),
        "monedas": random.randint(60, 120),
        "pociones": random.randint(2, 4),
        "arma": {},
        "armadura": {}
    }
    return nuevo


def usar_pocion(personaje):
    if personaje["pociones"] >= 1:
        personaje["pociones"] = personaje["pociones"] - 1
        personaje["vida_actual"] = personaje["vida_actual"] + 40
        if personaje["vida_actual"] > personaje["vida_maxima"]:
            personaje["vida_actual"] = personaje["vida_maxima"]
        print("Usaste una poción. Vida:", personaje["vida_actual"], "/", personaje["vida_maxima"])
    else:
        print("No te quedan pociones.")


def visitar_tienda(personaje, catalogo_armas, catalogo_armaduras):
    print("=== TIENDA ===")
    print("Monedas:", personaje["monedas"])
    print("Armas:")
    for clave in catalogo_armas:
        arma = catalogo_armas[clave]
        print("-", arma["nombre"], "| Daño:", arma["daño"], "| Crítico: x", arma["critico"], "| Precio:", arma["precio"])
    print("Armaduras:")
    for clave in catalogo_armaduras:
        armadura = catalogo_armaduras[clave]
        print("-", armadura["nombre"], "| Resistencia:", armadura["resistencia"], "| Precio:", armadura["precio"])

    elegido = input("Nombre del item a comprar: ").lower()
    encontrado = False

    for clave in catalogo_armas:
        arma = catalogo_armas[clave]
        if arma["nombre"].lower() == elegido:
            encontrado = True
            if personaje["monedas"] >= arma["precio"]:
                personaje["monedas"] = personaje["monedas"] - arma["precio"]
                personaje["arma"] = arma
                print("Compraste:", arma["nombre"])
            else:
                print("Fondos insuficientes.")

    for clave in catalogo_armaduras:
        armadura = catalogo_armaduras[clave]
        if armadura["nombre"].lower() == elegido:
            encontrado = True
            if personaje["monedas"] >= armadura["precio"]:
                personaje["monedas"] = personaje["monedas"] - armadura["precio"]
                personaje["armadura"] = armadura
                print("Compraste:", armadura["nombre"])
            else:
                print("Fondos insuficientes.")

    if encontrado == False:
        print("Ese item no existe.")


def iniciar_combate(personaje, enemigo):
    vida_enemigo = enemigo["vida"]
    print("¡Aparece un", enemigo["nombre"], "con", vida_enemigo, "de vida!")

    while vida_enemigo > 0 and personaje["vida_actual"] > 0:
        daño = personaje["fuerza"]
        multiplicador = 2
        if personaje["arma"] != {}:
            daño = daño + personaje["arma"]["daño"]
            multiplicador = personaje["arma"]["critico"]

        tirada = random.randint(1, 100)
        if tirada <= personaje["suerte"]:
            daño = daño * multiplicador
            print("¡Golpe crítico! Hiciste", daño, "de daño.")
        else:
            print("Atacás y hacés", daño, "de daño.")
        vida_enemigo = vida_enemigo - daño

        if vida_enemigo > 0:
            daño_enemigo = enemigo["daño"]
            if personaje["armadura"] != {}:
                daño_enemigo = daño_enemigo - personaje["armadura"]["resistencia"]
            if daño_enemigo < 1:
                daño_enemigo = 1
            personaje["vida_actual"] = personaje["vida_actual"] - daño_enemigo
            if personaje["vida_actual"] < 0:
                personaje["vida_actual"] = 0
            print("El", enemigo["nombre"], "te hace", daño_enemigo, "de daño. Tu vida:", personaje["vida_actual"])

    if personaje["vida_actual"] > 0:
        personaje["monedas"] = personaje["monedas"] + enemigo["tesoro"]
        print("¡Ganaste! Recibís", enemigo["tesoro"], "monedas.")
    else:
        print("Has sido derrotado. Fin del juego.")
