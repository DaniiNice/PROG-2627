def OrdenInverso(nums):
    contador = nums
    for i in range(nums):
        print(contador)
        contador -= 1

numeros = int(input("Cuantos numeros deseas introducir: "))
OrdenInverso(numeros)