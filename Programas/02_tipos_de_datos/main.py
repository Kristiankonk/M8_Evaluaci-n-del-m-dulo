nombre = input("Ingresa tu nombre: ")
edad = int(input("Ingresa tu edad: "))
estatura = float(input("Ingresa tu estatura en metros: "))
estudiante = input("¿Eres estudiante? (s/n): ").lower() == "s"
print("\nDatos:")
print(nombre, edad, estatura, estudiante)
