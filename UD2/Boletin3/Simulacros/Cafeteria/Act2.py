import random
def generaVentas():
    matrizNueva = []
    for fila in range(6):
        filaActual = []
        for columna in range(7):
            filaActual.append(random.randint(50, 500))
        matrizNueva.append(filaActual)
    # [X, X, X, X, X, X, X]
    # [X, X, X, X, X, X, X]
    # [X, X, X, X, X, X, X]
    # [X, X, X, X, X, X, X]
    # [X, X, X, X, X, X, X]
    # [X, X, X, X, X, X, X]
    return matrizNueva

def mejorDia(matriz):
    mayor = matriz[0][0]
    semana = 0
    dia = 0
    for fila in range(len(matriz)):
        for celda in range(len(matriz[fila])):
            if matriz[fila][celda] > mayor:
                mayor = matriz[fila][celda]
                semana = fila
                dia = celda
    return mayor, semana, dia


print("-- Act 1 --")
matriz = generaVentas()
print(f"{matriz}\n")

print("-- Act 2 --")
mayor, semana, dia = mejorDia(matriz)
print(f"La mayor venta fue {mayor} en la semana {semana + 1} y dia {dia + 1}")