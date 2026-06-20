def contar_caracteres(texto):
    conteo = {}
    for letra in texto.lower():
        if letra != " ":
            if letra in conteo:
                conteo[letra] += 1
            else:
                conteo[letra] = 1
    return conteo
        

print(contar_caracteres("Hola soy yo"))
