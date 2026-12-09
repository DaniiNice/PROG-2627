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

def semanaMasVentas(matriz):
    totales = totalPorSemana(matriz)
    mayor = totales[0]
    semana = 0
    for i in range(len(totales)):
        if totales[i] > mayor:
            mayor = totales[i]
            semana = i
    return semana

def calculaMediaColumna(matriz, columna):
    total = 0
    for fila in matriz:
        total += fila[columna]
    return total / len(matriz)

def mediasPorDia(matriz):
    medias = []
    for c in range(len(matriz[0])):
        medias.append(calculaMediaColumna(matriz, c))
    return medias


print("-- Act 1 --")
matriz = generaVentas()
print(f"{matriz}\n")

print("-- Act 2 --")
mayor, semana, dia = mejorDia(matriz)
print(f"Mejor venta: {mayor}€ en la semana {semana + 1} {dias_semana[dia]}\n")

print("-- Act 3 --")
total = totalPorSemana(matriz)
print(f"Semana 1: {total[0]}\nSemana 2: {total[1]}\nSemana 3: {total[2]}\nSemana 4: {total[3]}\nSemana 5: {total[4]}\nSemana 6: {total[5]}\n")

print("-- Act 4 --")
masVentas = semanaMasVentas(matriz)
print(f"La semaan con más ventas fue la semana {masVentas + 1}\n")

print("-- Act 5 --")
print(f"{calculaMediaColumna(matriz, 0)}€\n")

print("-- Act 6 --")
medias = mediasPorDia(matriz)
for i in range(len(medias)):
    print(f"{dias_semana[i]}: {medias[i]}€")