matriz = [[6, 2, 9, 4], [7, 5, 1, 8], [3, 10, 12, 0]]
# [6, 2, 9, 4]
# [7, 5, 1, 8]
# [3, 10, 12, 0]

def devuelveElemento(matriz, fila, columna):
    elemento = ""
    elemento = matriz[fila][columna]
    return elemento

def devuelveFila(matriz, fila):
    filaDevuelta = ""
    for i in matriz[fila]:
        filaDevuelta += str(i) + " "
    return filaDevuelta

def devuelveColumna(matriz, columna):
    columnaDevuelta = ""
    for i in matriz:
        columnaDevuelta += str(i[columna]) + "\n"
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


print("-- Act 1.A --")
print(f"{devuelveElemento(matriz, 2, 1)}\n")

print("-- Act 1.B --")
print(f"{devuelveFila(matriz, 2)}\n")

print("-- Act 1.C --")
print(f"{devuelveColumna(matriz, 2)}")

print("-- Act 2 --")
print(f"{mayores(matriz, 2)}\n")

print("-- Act 3 --")
print(f"{multiplos(matriz, 3)}")