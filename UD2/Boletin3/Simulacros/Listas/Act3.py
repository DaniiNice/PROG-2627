titulos = []
duraciones = []
bucle = True

def menu():
    print("""
    A. Añadir canción
    B. Duración total
    C. Canciones que caben en un tiempo
    Z. Salir""")
    opcion = input("Opcion: ").upper()
    return opcion

def anadir(titulos, duraciones, titulo, segundos):
    EstaTitulo = False
    if titulo not in titulos:
        EstaTitulo = True
        titulos.append(titulo)
        duraciones.append(segundos)
    return EstaTitulo

def duracion_total(duraciones):
    suma = 0
    for i in duraciones:
        suma += int(i)
    minutos = suma // 60
    segundos = suma % 60
    return minutos, segundos

while bucle:
    opcion = menu()

    match opcion:
        case "A":
            titulo = input("Titulo: ")
            segundos = input("Segundos: ")
            Estaya = anadir(titulos, duraciones, titulo, segundos)

            if Estaya:
                print("Canción añadida.")
            elif not Estaya:
                print("Ya existe una canción con ese título.")
            
        case "B":
            minutos, segundos = duracion_total(duraciones)
            print(f"Duración total: {minutos} min {segundos} s")

        case "C":
            print(f"C seleccionada")

        case "Z":
            print("FIN")
            bucle = False

        case _:
            print("Opción incorrecta")