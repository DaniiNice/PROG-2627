# ----------- Desc Funciones -----------
# buscaRegalo(carta, nombre): Busca el regalo correspondiente al usuario que se pide y lo devuelve, recorriendo la lista dividida por personas

CARTA = "ana:bici;luis:balon;marta:bici;omar:libro"
CATALOGO = "bici,balon,puzle,libro,patines,consola"
GRUPO = ["ana", "marta", "eva"]

def buscaRegalo(carta, nombre):
    personaRegalos = carta.split(";")
    # [ana:bici, luis:balon, marta:bici, omar:libro]
    regalo = None
    for i in range(len(personaRegalos)):
        personaActual = personaRegalos[i].split(":")
        if personaActual[0] == nombre:
            regalo = personaActual[1]
    if regalo is None:
        regalo = "No está en la lista"
    return regalo


print("-- Act 1 --")
print(buscaRegalo(CARTA, "luis"))
print(buscaRegalo(CARTA, "omar"))
print(buscaRegalo(CARTA, "eva"))
print(buscaRegalo("", "ana"))