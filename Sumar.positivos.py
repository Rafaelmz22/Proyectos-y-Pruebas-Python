def ver_positivos(numeros):
    resultado = []
    for i in range (len(numeros)):
        if numeros[i] >0:
            resultado.append(numeros[i])
    return resultado

print(ver_positivos([1,-3,8,9,-5]))


def sumar_positivos(numeros):
    resultado = []
    total = 0
    for i in range (len(numeros)):
        if numeros[i] >0:
            resultado.append(numeros[i])
            total =+ numeros[i]
            
    return total
    
print(sumar_positivos([1,-3,8,9,-5]))

