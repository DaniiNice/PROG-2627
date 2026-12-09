# ----------- Desc Funciones -----------
# muestraMenu(): Muestra el menu y devuelve la opcion elegida
# calculaPermisosATexto(fila): Junta todo los permisos en una cadena y lo devuelve
# ejecutaLs(permisos, recursos): Imprime todos los permisos y recursos existentes ordenados
# calculaValorNumericoChmod(fila): Calcula el valor que tiene el permiso en letra recorriendo la matriz y lo devuelve
# muestraValorNumerico(permisos, recursos): Imprime el recurso con su permiso en valor numerico seleccionado
# modificaPermisos(permisos, r, numero): Modifica el permiso seleccionado en una matriz nueva de permisos y lo devuelve
# ERROR en modificaPermisos: No imprime lo que se pide correctamente

RECURSOS = ["informe.txt", "web", "backup"]
PERMISOS = [["r", "w", "-"],    # permisos para informe.txt
            ["r", "w", "x"],    # permisos para web
            ["r", "-", "-"]]    # permisos para backup

bucle = True

def muestraMenu():
    print("""=== GESTIÓN DE PERMISOS ===
    Escriba una de estas palabras para ejecutar las siguientes opciones:
    ls      Para ver los permisos de todos los recursos
    num     Para ver el valor numérico de un recurso
    chmod   Para cambiar los permisos de un recurso
    exit    Si deseas salir y terminar el programa""")
    opcion = input("Opcion: ").lower()
    return opcion

def calculaPermisosATexto(fila):
    permisoCadena = ""
    for permisoLetra in fila:
        permisoCadena += permisoLetra
    return permisoCadena

def ejecutaLs(permisos, recursos):
    for i in range(len(recursos)):
        print(f"{calculaPermisosATexto(permisos[i])}  {recursos[i]}")

def calculaValorNumericoChmod(fila):
    permisoNum = 0
    for i in fila:
        if i == "r":
            permisoNum += 4
        elif i == "w":
            permisoNum += 2
        elif i == "x":
            permisoNum += 1
    return permisoNum

def muestraValorNumerico(permisos, recursos):
    posRecurso = int(input("Introduzca la posición del recurso: "))
    print(f"{recursos[posRecurso]}: {calculaValorNumericoChmod(permisos[posRecurso])}")

def modificaPermisos(permisos, r, numero):
    permisosNuevos = permisos
    permisoNum = numero
    for i in range(permisoNum):
        if permisoNum >= 4:
            permisosNuevos[r][i] = "r"
            permisoNum -= 4
        elif permisoNum == 2:
            permisosNuevos[r][i] = "w"
            permisoNum -= 2
        elif permisoNum == 1:
            permisosNuevos[r][i] = "x"
            permisoNum -= 1
    return permisosNuevos


while bucle:
    opcion = muestraMenu()

    match opcion:
        case "ls":
            print(f"Listando permisos")
            ejecutaLs(PERMISOS, RECURSOS)
            
        case "num":
            print(f"Calculando valor numérico")
            muestraValorNumerico(PERMISOS, RECURSOS)

        case "chmod":
            print(f"Cambiando permisos")
            print(modificaPermisos(PERMISOS, 0, 5))
            print(modificaPermisos(PERMISOS, 1, 6))
            print(modificaPermisos(PERMISOS, 2, 0))

        case "exit":
            print("Fin del programa")
            bucle = False

        case _:
            print("Comando no reconocido")