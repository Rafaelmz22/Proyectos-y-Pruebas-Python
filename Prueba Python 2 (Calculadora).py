while True:

    print("Elije una operación:")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    Calc = int(input(":"))

    if Calc == 1:
        num1 = int(input("Número 1:"))
        num2 = int(input("Número 2:"))
        print(num1 + num2)

    elif Calc == 2:
        num1 = int(input("Número 1:"))
        num2 = int(input("Número 2:"))
        print(num1 - num2)

    elif Calc == 3:
        num1 = int(input("Número 1:"))
        num2 = int(input("Número 2:"))
        print(num1 * num2)

    elif Calc == 4== 4:
        num1 = int(input("Número 1:"))
        num2 = int(input("Número 2:"))
        print(num1 / num2)
        
    else:print("Opción no válida")
    
    
    apagar = input("Quieres seguir usando la calculadora? ")
    if apagar  == "si":
        Calc
    else:
        break



    