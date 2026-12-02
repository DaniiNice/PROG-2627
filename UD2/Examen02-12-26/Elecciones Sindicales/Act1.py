# ----------- Desc Funciones -----------
# mostrar_menu(): Imprime el menu y devuelve la opcion seleccionada

bucle = True
def mostrar_menu():
    print("""===ELECCIONES SINDICALES===
    1) Registrar votos
    2) Sindicato más votado
    3) Resultados agrupados
    Introduce un número negativo para salir""")
    opcion = int(input("Opcion: "))
    return opcion

while bucle:
    opcion = mostrar_menu()

    if opcion == 1:
        print("Registrando")
            
    elif opcion == 2:
        print("Calculando el más votado")

    elif opcion == 3:
        print("Presentando resultados agrupados")

    elif opcion < 0:
        print("Fin del programa")
        bucle = False

    else:
        print("Opción incorrecta")