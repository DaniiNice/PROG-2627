# ----------- Desc Funciones -----------
# mostrar_menu(): Imprime el menu y devuelve la opcion seleccionada
# registrar_votos(sindicatosF, votosF): Registra los sindicales con sus votos y los devuelve en listas actualizadas
# mas_votado(sindicatosF, votosF): Imprime el sindicado mayor votado de los que se guardaron y devuelve el mayor guardado

sindicatos = []
votos = []
bucle = True

def mostrar_menu():
    print("""===ELECCIONES SINDICALES===
    1) Registrar votos
    2) Sindicato más votado
    3) Resultados agrupados
    Introduce un número negativo para salir""")
    opcion = int(input("Opcion: "))
    return opcion

def registrar_votos(sindicatosF, votosF):
    bucle = True
    sindicatosF.append(input("Nombre sindicato: "))

    while bucle:
        numVotos = int(input("Numero de votos: "))
        if numVotos >= 0:
            votosF.append(numVotos)
            bucle = False
        else:
            print("Error: Introduce un entero mayor o igual que 0")
    return sindicatosF, votosF

def mas_votado(sindicatosF, votosF):
    mayorVoto = votosF[0]
    mayorSindicato = sindicatosF[0]
    for i in range(len(votosF)):
        if mayorVoto < votosF[i]:
            mayorVoto = votosF[i]
            mayorSindicato = sindicatosF[i]
    return mayorSindicato, mayorVoto


while bucle:
    opcion = mostrar_menu()

    if opcion == 1:
        print("Registrando")
        sindicatos, votos = registrar_votos(sindicatos, votos)
            
    elif opcion == 2:
        print("Calculando el más votado")
        mayorSindicato, mayorVotado = mas_votado(sindicatos, votos)
        print(f"Sindicato más votado: {mayorSindicato} ({mayorVotado})")

    elif opcion == 3:
        print("Presentando resultados agrupados")

    elif opcion < 0:
        print("Fin del programa")
        bucle = False

    else:
        print("Opción incorrecta")