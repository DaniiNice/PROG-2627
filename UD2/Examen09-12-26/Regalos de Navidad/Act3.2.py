# ----------- Desc Funciones -----------
# buscaRegalo(carta, nombre): Busca el regalo correspondiente al usuario que se pide y lo devuelve, recorriendo la lista dividida por personas
# cuentaRegalo(carta, personas, regalo): Cuenta cuantos regalos han pedido ese regalo y lo devuelve, recorriendo las personas y los regalos
# daDeAltaRegalo(carta, nombre, regalo, catalogo): Agrega un regalo al final de una nueva carta y lo devuelve, recorriendo el catalogo existente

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

def daDeAltaRegalo(carta, nombre, regalo, catalogo):
    cartaNueva = carta
    anadido = False
    catalogoLimpio = catalogo.split(",")
    if regalo in catalogoLimpio and cuentaRegalo(carta, nombre, regalo) == 0:
        cartaNueva += f"{nombre}:{regalo}"
        anadido = True
    if not anadido:
        cartaNueva = carta
    return cartaNueva, anadido


print("-- Act 1 --")
print(buscaRegalo(CARTA, "luis"))
print(buscaRegalo(CARTA, "omar"))
print(buscaRegalo(CARTA, "eva"))
print(f"{buscaRegalo("", "ana")}\n")

print("-- Act 2 --")
print(cuentaRegalo(CARTA, GRUPO, "bici"))
print(cuentaRegalo(CARTA, GRUPO, "libro"))
print(cuentaRegalo(CARTA, ["omar", "luis"], "libro"))
print(f"{cuentaRegalo(CARTA, [], "bici")}\n")

print("-- Act 3.1 --")
print(daDeAltaRegalo(CARTA, "eva", "puzle", CATALOGO))
print(daDeAltaRegalo(CARTA, "eva", "dron", CATALOGO))
print(daDeAltaRegalo(CARTA, "eva", "bal", CATALOGO))
print(daDeAltaRegalo(CARTA, "luis", "puzle", CATALOGO))
print(f"{daDeAltaRegalo("", "eva", "patines", CATALOGO)}\n")

print("-- Act 3.2 --")
print("Registro en la carta de Navidad.")
peticiones = int(input("¿Cuántas peticiones quieres registrar?: "))

for i in range(peticiones):
    bucle = True
    nombre = input("Introduce el nombre de la persona: ")
    regalo = input(f"Introduce un regalo de entre estos: {CATALOGO}: ")
    if regalo in CATALOGO:
        print("Regalo añadido")
        print(f"Carta: {daDeAltaRegalo(CARTA, nombre, regalo, CATALOGO)}")
    else:
        print("No se ha podido añadir el regalo")