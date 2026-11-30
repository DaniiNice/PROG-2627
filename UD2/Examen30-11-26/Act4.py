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

# Imprime la fase solicitada con los datos ya guardados si existen
def listarPuntuacionesEquipo(faseF, inicialF, semifinalF, finalF):
    listaElegida = []
    if faseF == "inicial":
        listaElegida = inicialF
    elif faseF == "semifinal":
        listaElegida = semifinalF
    elif faseF == "final":
        listaElegida = finalF

    if len(listaElegida) < 1:
        print(f"""===================================
La Fase {faseF} no ha sido registrada en el sistema
===================================""")
    else:
        print(f"""===================================
Fase {faseF} 
===================================""")

        for i in range(0, len(listaElegida), 2):
            print(f"El equipo {listaElegida[i]} ha obtenido {listaElegida[i + 1]} puntos")

# Calcula y imprime los equipos que se clasifican de la fase seleccionada
def calculaClasificados(fase2F, inicialF, semifinalF, finalF):
    listaElegida = []
    datosResultantes = 0
    if fase2F == "inicial":
        listaElegida = inicialF
        datosResultantes = 4
    elif fase2F == "semifinal":
        listaElegida = semifinalF
        datosResultantes = 2
    elif fase2F == "final":
        listaElegida = finalF
        datosResultantes = 1

    if len(listaElegida) < 1:
        print(f"""===================================
La Fase {fase2F} no ha sido registrada en el sistema
===================================""")
    else:
        print(f"""===================================
Clasificados en Fase {fase2F} 
===================================""")

        copia = listaElegida[:]
        for i in range(datosResultantes):
            mejorPuntos = -1
            posMejor = 0

            for i in range(0, len(copia), 2):
                puntosActuales = int(copia[i + 1])
                if puntosActuales > mejorPuntos:
                    mejorPuntos = puntosActuales
                    posMejor = i
        
            print(f"El equipo {copia[posMejor]} con {copia[posMejor + 1]} puntos")
            copia.pop(posMejor)
            copia.pop(posMejor)


while bucle:
    equipos = []
    puntuaciones = []
    opcion = menu()
    
    match opcion:
        case "R":
            bucle2 = True
            while bucle2:
                faseActual = input("Indique la fase a registrar (inicial, semifinal, final): ").lower()
                if faseActual in ["inicial", "semifinal", "final"]:
                    bucle2 = False
                    inicial, semifinal, final = registroPuntuaciones(faseActual, equipos, puntuaciones, inicial, semifinal, final)
                else:
                    print("Opción invalida")
            
        case "L":
            bucle3 = True
            while bucle3:
                fase = input("Indique la fase a revisar (inicial, semifinal, final): ").lower()
                if fase in ["inicial", "semifinal", "final"]:
                    bucle3 = False
                    listarPuntuacionesEquipo(fase, inicial, semifinal, final)
                else:
                    print("Opción invalida")

        case "C":
            bucle4 = True
            while bucle4:
                fase2 = input("Indique la fase a revisar (inicial, semifinal, final): ").lower()
                if fase2 in ["inicial", "semifinal", "final"]:
                    bucle4 = False
                    calculaClasificados(fase2, inicial, semifinal, final)
                else:
                    print("Opción invalida")

        case "S":
            print("FIN")
            bucle = False

        case _:
            print("Opción incorrecta")