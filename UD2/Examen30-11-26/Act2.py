inicial = []
semifinal = []
final = []
bucle = True

# Imprime el menu y devuelve la opcion seleccionada
def menu():
    print("""===============================
    R) Registrar puntuaciones de equipo
    L) Listar equipos y su puntuación por fase
    C) Clasificados por fase
    S) Salir
===============================""")
    opcion = input("Opcion: ").upper()
    return opcion

# Pedimos los datos de cada equipo de la fase indicada y devuelve la lista de ellos
def registroPuntuaciones(faseActualF, equiposF, puntuacionesF, inicialF, semifinalF, finalF):
    datos = 0
    if faseActualF == "inicial":
        datos = 8
    elif faseActualF == "semifinal":
        datos = 4
    elif faseActualF == "final":
        datos = 2

    for i in range(datos):
        print(f"Indique lo siguiente con el mismo formato del equipo:")
        print("nombre de equipo:puntuación obtenida")
        cadena = input()
        cadenaDiv = cadena.split(":")
        equiposF.append(cadenaDiv[0])
        puntuacionesF.append(cadenaDiv[1])

        if faseActualF == "inicial":
            inicialF.append(equiposF[i])
            inicialF.append(puntuacionesF[i])
        elif faseActualF == "semifinal":
            semifinalF.append(equiposF[i])
            semifinalF.append(puntuacionesF[i])
        elif faseActualF == "final":
            finalF.append(equiposF[i])
            finalF.append(puntuacionesF[i])

    print("""===========================================
Datos registrados correctamente
===========================================""")
    return inicialF, semifinalF, finalF


while bucle:
    equipos = []
    puntuaciones = []
    opcion = menu()
    
    match opcion:
        case "R":
            bucle2 = True
            while bucle2:
                faseActual = input("Indique la fase actual (inicial, semifinal, final): ").lower()
                if faseActual in ["inicial", "semifinal", "final"]:
                    bucle2 = False
                    inicial, semifinal, final = registroPuntuaciones(faseActual, equipos, puntuaciones, inicial, semifinal, final)
                else:
                    print("Opción invalida")
            
        case "L":
            print(f"L seleccionada")

        case "C":
            print(f"C seleccionada")

        case "S":
            print("FIN")
            bucle = False

        case _:
            print("Opción incorrecta")