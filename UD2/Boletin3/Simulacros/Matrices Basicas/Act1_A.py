matriz = [[6, 2, 9, 4], [7, 5, 1, 8], [3, 10, 12, 0]]
# [6, 2, 9, 4]
# [7, 5, 1, 8]
# [3, 10, 12, 0]

def devuelveElemento(matriz, fila, columna):
    elemento = ""
    elemento = matriz[fila][columna]
    return elemento

print(devuelveElemento(matriz, 2, 1))