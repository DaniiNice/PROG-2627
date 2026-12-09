# ----------- Desc Funciones -----------
# muestraMenu(): Muestra el menu y devuelve la opcion elegida
# calculaPermisosATexto(fila): Junta todo los permisos en una cadena y lo devuelve
# ejecutaLs(permisos, recursos): Imprime todos los permisos y recursos existentes ordenados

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


while bucle:
    opcion = muestraMenu()

    match opcion:
        case "ls":
            print(f"Listando permisos")
            ejecutaLs(PERMISOS, RECURSOS)
            
        case "num":
            print(f"Calculando valor numérico")

        case "chmod":
            print(f"Cambiando permisos")

        case "exit":
            print("Fin del programa")
            bucle = False

        case _:
            print("Comando no reconocido")