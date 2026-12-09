import random
dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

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

def totalPorSemana(matriz):
    semanasVentas = []
    for fila in matriz:
        suma = 0
        for celda in fila:
            suma += celda
        semanasVentas.append(suma)
    return semanasVentas


print("-- Act 1 --")
matriz = generaVentas()
print(f"{matriz}\n")

print("-- Act 2 --")
mayor, semana, dia = mejorDia(matriz)
print(f"Mejor venta: {mayor}€ en la semana {semana + 1} {dias_semana[dia]}\n")

print("-- Act 3 --")
semanas = totalPorSemana(matriz)
print(f"Semana 1: {semanas[0]}\nSemana 2: {semanas[1]}\nSemana 3: {semanas[2]}\nSemana 4: {semanas[3]}\nSemana 5: {semanas[4]}\nSemana 6: {semanas[5]}")