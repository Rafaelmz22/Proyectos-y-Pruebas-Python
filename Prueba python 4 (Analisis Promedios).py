while True:
    print("¿Qué operación deseas realizar?")
    opcion =int(input("Elije la opcion deseada: 1. Promedio de x numeros. 2. Maximo de x numeros. 3. Minimo de x numeros. "))

    if opcion == 1:
        cantidad = int(input("¿Cuántos números deseas promediar? "))
        suma = 0
        for i in range(cantidad):
            numero = float(input(f"Introduce el número {i+1}: "))
            suma += numero
        promedio = suma / cantidad
        print(f"El promedio es: {promedio}")    

    elif opcion == 2:
        cantidad = int(input("¿Cuántos números deseas comparar? "))
        maximo = float(input("Introduce el número 1: "))
        for i in range(1, cantidad):
            numero = float(input(f"Introduce el número {i+1}: "))
            if numero > maximo:
                maximo = numero
        print(f"El número máximo es: {maximo}")

    elif opcion == 3:
        cantidad = int(input("¿Cuántos números deseas comparar? "))
        minimo = float(input("Introduce el número 1: "))
        for i in range(1, cantidad):
            numero = float(input(f"Introduce el número {i+1}: "))
            if numero < minimo:
                minimo = numero
        print(f"El número mínimo es: {minimo}")

    else:
        print("Opción no válida. Por favor, elige 1, 2 o 3.")
