def invertir_numeros (numeros):
    resultado = []
    for i in range(len(numeros)-1, -1 ,-1):
        resultado.append(numeros[i])
    return resultado
print(invertir_numeros([1,2,3,4,5]))