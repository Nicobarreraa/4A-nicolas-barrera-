import random
from entidades import *
from funciones import *

nombre = input("Nombre de tu personaje: ")
jugador = crear_personaje(nombre)
mostrar_personaje(jugador)

opcion = 0

while opcion != 5 and jugador["vida_actual"] > 0:
    print()
    print("=== RPG ===")
    print("1. Ver personaje")
    print("2. Usar poción")
    print("3. Visitar tienda")
    print("4. Combatir")
    print("5. Salir")
    opcion = int(input("Elegí una opción: "))

    if opcion == 1:
        mostrar_personaje(jugador)

    elif opcion == 2:
        usar_pocion(jugador)

    elif opcion == 3:
        visitar_tienda(jugador, catalogo_armas, catalogo_armaduras)

    elif opcion == 4:
        clave = random.choice(list(catalogo_enemigos))
        iniciar_combate(jugador, catalogo_enemigos[clave])

    elif opcion == 5:
        print("Hasta luego")

    else:
        print("Opción inválida.")
