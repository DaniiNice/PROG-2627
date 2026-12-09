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

print("-- Act 1 --")
print(f"{generaVentas()}")