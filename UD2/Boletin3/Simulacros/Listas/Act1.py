bucle = True

def menu():
    print("""
    A. Añadir canción
    B. Duración total
    C. Canciones que caben en un tiempo
    Z. Salir""")
    opcion = input("Opcion: ").upper()
    return opcion

while bucle:
    opcion = menu()

    match opcion:
        case "A":
            print(f"A seleccionada")
            
        case "B":
            print(f"B seleccionada")

        case "C":
            print(f"C seleccionada")

        case "Z":
            print("FIN")
            bucle = False

        case _:
            print("Opción incorrecta")