matriz = [[6, 2, 9, 4], [7, 5, 1, 8], [3, 10, 12, 0]]
# [6, 2, 9, 4]
# [7, 5, 1, 8]
# [3, 10, 12, 0]

matrizDiagonal = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
# [1, 2, 3, 4]
# [5, 6, 7, 8]
# [9, 10, 11, 12]
# [13, 14, 15, 16]

def devuelveElemento(matriz, fila, columna):
    elemento = ""
    elemento = matriz[fila][columna]
    return elemento

def devuelveFila(matriz, fila):
    filaDevuelta = []
    for i in matriz[fila]:
        filaDevuelta.append(i)
    return filaDevuelta

def devuelveColumna(matriz, columna):
    columnaDevuelta = []
    for i in matriz:
        columnaDevuelta.append(i[columna])
    return columnaDevuelta

def mayores(matriz, valor):
    mayores = 0
    for fila in matriz:
        for celda in fila:
            if celda > valor:
                mayores += 1
    return mayores

def multiplos(matriz, multiple):
    multiplos = []
    for fila in matriz:
        for celda in fila:
            if celda % multiple == 0:
                multiplos.append(celda)
    return multiplos

def sumaColumna(matriz, columna):
    suma = 0
    for i in matriz:
        suma += i[columna]
    return suma

def sumaColumnasImpares(matriz):
    total = 0
    for columna in range(1, len(matriz[0]), 2):
        total += sumaColumna(matriz, columna)
    return total

def minimoFila(matriz, fila):
    minimo = matriz[fila][0]
    for celda in matriz[fila]:
        if celda < minimo:
            minimo = celda
    return minimo

def minimoTotal(matriz):
    minimo = matriz[0][0]
    for fila in range(len(matriz)):
        x = minimoFila(matriz, fila)
        if x < minimo:
            minimo = x
    return minimo

def traspuesta(matriz):
    matrizTraspuesta = []
    for columna in range(len(matriz[0])):
        matrizTraspuesta.append(devuelveColumna(matriz, columna)) 
    return matrizTraspuesta

def esCuadrada(matriz):
    cuadrada = False
    if len(matriz) == len(matriz[0]):
        cuadrada = True
    return cuadrada

def devuelveDiagonalPrincipal(matriz):
    diagonal = []
    cont = 0
    if esCuadrada(matriz):
        for fila in matriz:
            diagonal.append(fila[cont])
            cont += 1
    return diagonal

def devuelveDiagonalSecundaria(matriz):
    diagonal = []
    cont = -1
    if esCuadrada(matriz):
        for fila in matriz:
            diagonal.append(fila[cont])
            cont -= 1
    return diagonal

def sumaDiagonal(matriz, esPrincipal):
    diagonal = []
    suma = 0
    if esPrincipal:
        diagonal = devuelveDiagonalPrincipal(matriz)
        for i in diagonal:
            suma += i
    else:
        diagonal = devuelveDiagonalSecundaria(matriz)
        for i in diagonal:
            suma += i
    return suma

def tablaMultiplicar():
    matrizNueva = []
    for fila in range(5):
        filaActual = []
        for columna in range(6):
            filaActual.append((fila + 1) * (columna + 1))
        matrizNueva.append(filaActual)
    # [1, 2, 3, 4, 5, 6]
    # [2, 4, 6, 8, 10, 12]
    # [3, 6, 9, 12, 15, 18]
    # [4, 8, 12, 16, 20, 24]
    # [5, 10, 15, 20, 25, 30]
    return matrizNueva


print("-- Act 1.A --")
print(f"{devuelveElemento(matriz, 2, 1)}\n")

print("-- Act 1.B --")
print(f"{devuelveFila(matriz, 2)}\n")

print("-- Act 1.C --")
print(f"{devuelveColumna(matriz, 2)}\n")

print("-- Act 2 --")
print(f"{mayores(matriz, 2)}\n")

print("-- Act 3 --")
print(f"{multiplos(matriz, 3)}\n")

print("-- Act 4 --")
print(f"{sumaColumna(matriz, 2)}")
print(f"{sumaColumnasImpares(matriz)}\n")

print("-- Act 5.A --")
print(f"{minimoFila(matriz, 2)}\n")

print("-- Act 5.B --")
print(f"{minimoTotal(matriz)}\n")

print("-- Act 6 --")
print(f"{traspuesta(matriz)}\n")

print("-- Act 7.A --")
print(f"{esCuadrada(matriz)}")
print(f"{esCuadrada(matrizDiagonal)}\n")

print("-- Act 7.B --")
print(f"{devuelveDiagonalPrincipal(matriz)}")
print(f"{devuelveDiagonalPrincipal(matrizDiagonal)}")
print(f"{devuelveDiagonalSecundaria(matrizDiagonal)}\n")

print("-- Act 7.C --")
print(f"{sumaDiagonal(matrizDiagonal, True)}")
print(f"{sumaDiagonal(matrizDiagonal, False)}\n")

print("-- Act 8 --")
print(f"{tablaMultiplicar()}")