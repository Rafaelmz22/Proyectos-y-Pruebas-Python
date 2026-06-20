def promedio(lista):
    if len(lista) == 0:
        raise ValueError("La lista no puede estar vacía")
    return sum(lista) / len(lista)

def maximo(lista):
    if len(lista) == 0:
        raise ValueError("La lista no puede estar vacía")
    max_num = lista[0]
    for num in lista:
        if num > max_num:
            max_num = num
    return max_num

def minimo(lista):
    if len(lista) == 0:
        raise ValueError("La lista no puede estar vacía")
    min_num = lista[0]
    for num in lista:
        if num < min_num:
            min_num = num
    return min_num  
if __name__ == "__main__":
    datos = [10, 5, 8, 20, 3]

entrada = input("Ingrese números separados por coma: ")
numeros_str = entrada.split(",")
numeros = []    
lista_numeros = [float(num.strip()) for num in numeros_str if num.strip()]
print("Promedio:", promedio(lista_numeros))
print("Máximo:", maximo(lista_numeros))
print("Mínimo:", minimo(lista_numeros))