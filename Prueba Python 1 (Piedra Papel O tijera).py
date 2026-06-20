import random

while True:
    Opciones=["piedra", "papel", "tijeras"]
    print("Bienvenido a piedra papel o tijera, Por favor escoge uno")
    persona = input("Cual escoges?")
    maquina = random.choice(Opciones)
    print(maquina)
    if persona =="papel":
        if maquina == "papel":
            print("empatamos")
        elif maquina == "tijeras":
            print("Perdiste")
        elif maquina =="piedra":
            print("Ganaste")
        break

    elif persona =="tijeras":
        if maquina == "papel":
            print("Ganaste")
        elif maquina == "tijeras":
            print("Empate")
        elif maquina =="piedra":
            print("Perdiste")
        break

    elif persona =="piedra":
        if maquina == "papel":
            print("Perdiste")
        elif maquina == "tijeras":
            print("Ganaste")
        elif maquina =="piedra":
            print("Empatamos")
        break

    else:
        print("Error escoge una opcion valida")
    
