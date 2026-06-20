print("Bienvenido a la calculadora de edad\n")

dias = 365
meses= 12
años = 2026


while True:
    dia = int(input("Ingresa tu dia de nacimiento: "))
    mes = int(input("Ingresa tu mes de nacimiento: "))
    año = int(input("Ingresa tu año de nacimiento: "))
    
    if dia > 31 or dia < 0:
        print("Ingresa una opccion valida")
        break

    elif mes > 12 or mes < 0:
        print("Ingresa una opccion valida")
        break

    elif año > 2026 or año < 0:
        print("Ingresa una opccion valida")
        break


    print("Confirma tus datos","dia:",dia,"mes:",mes,"año",año)
    print("Tienes", años - año,"Años")
    print( meses - mes,"Meses")
    print( dias - dia,"Dias")

