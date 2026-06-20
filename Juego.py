import random

while True:

    opciones = ["piedra","papel","tijeras"]
    pc = random.choice(opciones)
    print(opciones)
    jugador = input("Escoge una opccion: ").lower()

    if jugador == "piedra":
        if pc =="piedra":
            print("Yo escogi:",pc)
            print("Empate")
        elif pc =="tijeras":
            print("Yo escogi:",pc)
            print("Ganaste")
        elif pc =="papel":
            print("Yo escogi:",pc)
            print("Perdiste")


    if jugador == "papel":
        if pc =="piedra":
            print("Yo escogi:",pc)
            print("Ganaste")
        elif pc =="tijeras":
            print("Yo escogi:",pc)
            print("Perdiste")
        elif pc =="papel":
            print("Yo escogi:",pc)
            print("Empatamos")

    if jugador == "tijeras":
        if pc =="piedra":
            print("Yo escogi:",pc)
            print("Perdiste")
        elif pc =="tijeras":
            print("Yo escogi:",pc)
            print("Empatamos")
        elif pc =="papel":
            print("Yo escogi:",pc)
            print("Ganaste")

    juego = input("Quieres seguir jugando?")
    if juego== "si":
        jugador
    else:
        break