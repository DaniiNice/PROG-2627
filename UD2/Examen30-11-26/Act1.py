# Imprime el menu y devuelve la opcion seleccionada
bucle = True

def menu():
    print("""===============================
    R) Registrar puntuaciones de equipo
    L) Listar equipos y su puntuación por fase
    C) Clasificados por fase
    S) Salir
===============================""")
    opcion = input("Opcion: ").upper()
    return opcion

while bucle:
    opcion = menu()

    match opcion:
        case "R":
            print(f"R seleccionada")
            
        case "L":
            print(f"L seleccionada")

        case "C":
            print(f"C seleccionada")

        case "S":
            print("FIN")
            bucle = False

        case _:
            print("Opción incorrecta")