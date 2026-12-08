lista = []
bucle = True

def estaOrdenadaAscendemente(lista):
    ascendente = True
    for i in range(len(lista) - 1):
        if lista[i] > lista[i+1]:
            ascendente = False
        else:
            i += 1
    return ascendente

def cargarLista(num, lista, bucle):
    if num >= 0 and num <= 9:
        lista.append(num)
    else:
        bucle = False
    return lista, bucle

while bucle:
    num = int(input("Dime un numero del 0 al 9: "))
    lista, bucle = cargarLista(num, lista, bucle)

print("Esta ordenada ascendentemente?:")
print(estaOrdenadaAscendemente(lista))