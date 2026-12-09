# ----------- Desc Funciones -----------
# buscaRegalo(carta, nombre): Busca el regalo correspondiente al usuario que se pide y lo devuelve, recorriendo la lista dividida por personas
# cuentaRegalo(carta, personas, regalo): Cuenta cuantos regalos han pedido ese regalo y lo devuelve, recorriendo las personas y los regalos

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

def cuentaRegalo(carta, personas, regalo):
    cont = 0
    for i in personas:
        regaloEncontrado = buscaRegalo(carta, i)
        if regaloEncontrado == regalo:
            cont += 1
    return cont


print("-- Act 1 --")
print(buscaRegalo(CARTA, "luis"))
print(buscaRegalo(CARTA, "omar"))
print(buscaRegalo(CARTA, "eva"))
print(f"{buscaRegalo("", "ana")}\n")

print("-- Act 2 --")
print(cuentaRegalo(CARTA, GRUPO, "bici"))
print(cuentaRegalo(CARTA, GRUPO, "libro"))
print(cuentaRegalo(CARTA, ["omar", "luis"], "libro"))
print(cuentaRegalo(CARTA, [], "bici"))