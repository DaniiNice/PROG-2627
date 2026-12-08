lista = [[8, 1, 6], [3, 5, 7], [4, 9, 2]]
lista2 = []
imprimir = True

def imprimeFilas(listas):
    for i in range(len(listas)):
        print(listas[i])

def reverseFilas(listas):
    contador = -1
    for i in range(len(listas)):
        print(listas[contador])
        contador -= 1

def filaInvertida(listas, listas2, imprimirs):
    if imprimirs:
        for i in range(len(listas)):
            print(listas[i][::-1])
    else:
        for i in range(len(listas)):
            listas2.append(listas[i][::-1])
    return listas2

def imprimeMatrizInvertida(listas, listas2, imprimirs):
    imprimirs = False
    filaInvertida(listas, listas2, imprimirs)
    reverseFilas(listas2)
    return imprimirs

#print(len(lista)) # cantidad de sublistas
#print(len(lista[1])) # cantidad de elementos dentro de una sublista

imprimeFilas(lista)
print("-------------")
reverseFilas(lista)
print("-------------")
filaInvertida(lista, lista2, imprimir)
print("-------------")
imprimeMatrizInvertida(lista, lista2, imprimir)