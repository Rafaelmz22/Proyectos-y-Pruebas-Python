edad = int(input("Introduce tu edad: "))

if edad < 0:        
    print("La edad no puede ser negativa.")
elif edad < 10:
    print("Eres un niño.")   
elif edad < 18:
    print("Eres menor de edad.")    
elif edad < 65:
    print("Eres adulto.")   
elif edad < 100:
    print("Eres adulto mayor.")

else:
    print("Edad no válida.")
