# ----------- Desc Funciones -----------
# crear_tablero(): Crea un tablero vacio y lo devuelve guardado en una lista
# mostrar_tablero(t): Imprime el tablero que se le indique

GANA_POR_FILA = [["X", "X", "X"], ["-", "O", "-"], ["-", "-", "O"]]
GANA_POR_COLUMNA = [["X", "O", "-"], ["X", "O", "-"], ["X", "-", "-"]]

def crear_tablero():
    matriz = [["-", "-", "-"], ["-", "-", "-"], ["-", "-", "-"]]
    return matriz

def mostrar_tablero(t):
    for i in range(len(t)):
        print(t[i])


mostrar_tablero(GANA_POR_FILA)
print("")
mostrar_tablero(crear_tablero())