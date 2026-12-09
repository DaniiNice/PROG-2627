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


print("-- Act 1.A --")
print(f"{devuelveElemento(matriz, 2, 1)}\n")

print("-- Act 1.B --")
print(f"{devuelveFila(matriz, 2)}\n")

print("-- Act 1.C --")
print(f"{devuelveColumna(matriz, 2)}")