# ----------- Desc Funciones -----------
# crear_tablero(): Crea un tablero vacio y lo devuelve guardado en una lista
# mostrar_tablero(t): Imprime el tablero que se le indique
# colocar(t, fila, columna, ficha): Comprueba que al colocar una ficha este vacia o fuera y devuelve verdadero o falso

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