
contactos = {}
while True:
    print("\n1) Agregar  2) Ver  3) Buscar  0) Salir")
    op = input("Opción: ")
    if op == "1":
        n = input("Nombre: "); t = input("Teléfono: ")
        contactos[n] = t
    elif op == "2":
        print(contactos)
    elif op == "3":
        n = input("Buscar: ")
        print(contactos.get(n, "No existe"))
    elif op == "0":
        break
