# ----------- Desc Funciones -----------
# mostrar_menu(): Imprime el menu y devuelve la opcion seleccionada
# registrar_votos(sindicatosF, votosF): Registra los sindicales con sus votos y los devuelve en listas actualizadas
# mas_votado(sindicatosF, votosF): Imprime el sindicado mayor votado de los que se guardaron y devuelve el mayor guardado
# agrupar_votos(): Limpia las listas ya existentes de forma sin duplicados y devuelve en listas nuevas
# ERROR: Me da error de index count al agrupar votos, por falta de tiempo pase al siguiente examen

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
    sindicatosF.append(input("Nombre sindicato: ").upper())

    while bucle:
        numVotos = int(input("Numero de votos: "))
        if numVotos >= 0:
            votosF.append(numVotos)
            bucle = False
        else:
            print("Error: Introduce un entero mayor o igual que 0")
    return sindicatosF, votosF

def mas_votado(sindicatosF, votosF):
    mayorVotoF = votosF[0]
    mayorSindicatoF = sindicatosF[0]
    for i in range(len(votosF)):
        if mayorVotoF < votosF[i]:
            mayorVotoF = votosF[i]
            mayorSindicatoF = sindicatosF[i]
    return mayorSindicatoF, mayorVotoF

def agrupar_votos(sindicatosF, votosF, limpSindicatosF, limpVotosF):
    votosSumaF = 0
    nombresRepes = []
    limpSindicatosF = sindicatosF[:]
    limpVotosF = votosF[:]

    for i in range(0, len(limpSindicatosF)):
        if limpSindicatosF[i] == limpSindicatosF[i + 1]:
            nombresRepes.append(i)

        if len(nombresRepes) > 0:
            for i in range(len(nombresRepes)):
                limpSindicatosF.pop(nombresRepes[i])

    for i in range(len(limpSindicatosF)):
        print(f"{limpSindicatosF[i]}: {limpVotosF[i]}")
        votosSumaF += limpVotosF
    return limpSindicatosF, limpVotosF, votosSumaF


while bucle:
    limpSindicatos = []
    limpVotos = []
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
        limpSindicatos, limpVotos, votosSuma = agrupar_votos(sindicatos, votos, limpSindicatos, limpVotos)
        print(f"Total de votos: {votosSuma}")

    elif opcion < 0:
        print("Fin del programa")
        bucle = False

    else:
        print("Opción incorrecta")