# ----------- Desc Funciones -----------
# crear_tablero(): Crea un tablero vacio y lo devuelve guardado en una lista
# mostrar_tablero(t): Imprime el tablero que se le indique
# colocar(t, fila, columna, ficha): Comprueba que al colocar una ficha este vacia o fuera y devuelve verdadero o falso
# fila_completa(t, ficha): Comprueba si alguna fila esta llena de la ficha indicada y devuelve verdadero o falso
# ERROR: El print no devuelve nada, por falta de tiempo entrego hasta donde tengo

GANA_POR_FILA = [["X", "X", "X"], ["-", "O", "-"], ["-", "-", "O"]]
GANA_POR_COLUMNA = [["X", "O", "-"], ["X", "O", "-"], ["X", "-", "-"]]

def crear_tablero():
    matriz = [["-", "-", "-"], ["-", "-", "-"], ["-", "-", "-"]]
    return matriz

def mostrar_tablero(t):
    for i in range(len(t)):
        print(t[i])

def colocar(t, fila, columna, ficha):
    espacioLibre = False
    error = False

    if fila > 2 or columna > 2:
        error = True

    if not error:
        if t[fila][columna] == "-":
            t[fila][columna] = ficha
            espacioLibre = True
    print(espacioLibre)
    return espacioLibre

def fila_completa(t, ficha):
    filaLlena = False
    error = False
    cont = 0
    
    for i in range(len(t)):
        if i > 3:
            error = True

        if not error:
            if t[i][i] == ficha:
                cont += 1

    if cont == 3:
        filaLlena = True
    return filaLlena

matriz = crear_tablero()

print("-- Act1 --")
mostrar_tablero(GANA_POR_FILA)
print("")
mostrar_tablero(crear_tablero())
print("")

print("-- Act2 --")
colocar(matriz, 0, 0, "X")
colocar(matriz, 0, 0, "O")
colocar(matriz, 3, 1, "X")
print(matriz[0][0])
print("")

print("-- Act3 --")
fila_completa(GANA_POR_FILA, "X")
fila_completa(GANA_POR_COLUMNA, "O")
fila_completa(GANA_POR_FILA, "X")