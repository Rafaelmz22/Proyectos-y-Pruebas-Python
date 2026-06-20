while True:
    nombres = input("Escribe los nombres que quieres organizar Separados por una coma: ").strip()
    lista_nombres = nombres.split(",")
    nombres_organizados = []

    for nombre in lista_nombres:
        nombre_formateado = nombre.strip().capitalize()
        nombres_organizados.append(nombre_formateado)

    else:
        nombres_organizados.sort()

    print(nombres_organizados)