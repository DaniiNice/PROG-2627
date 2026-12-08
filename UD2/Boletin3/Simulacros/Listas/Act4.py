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

def cuantas_caben(duraciones, limite):
    canciones = 0
    tiempo = 0
    caben = 0
    pos = 0
    espacio = True

    while espacio and pos < len(duraciones):
        canciones += duraciones[pos]
        if canciones <= limite:
            caben += 1
            tiempo = canciones
        else:
            espacio = False
        pos += 1
    restante = limite - tiempo
    return caben, restante

while bucle:
    opcion = menu()
    
    match opcion:
        case "A":
            titulo = input("Titulo: ")
            segundos = int(input("Segundos: "))
            Estaya = anadir(titulos, duraciones, titulo, segundos)

            if Estaya:
                print("Canción añadida.")
            else:
                print("Ya existe una canción con ese título.")
            
        case "B":
            minutos, segundos = duracion_total(duraciones)
            print(f"Duración total: {minutos} min {segundos} s")

        case "C":
            limite = int(input("Límite en segundos: "))
            canciones, sobra = cuantas_caben(duraciones, limite)
            print(f"Caben {canciones} canciones y sobran {sobra} s")

        case "Z":
            print("FIN")
            bucle = False

        case _:
            print("Opción incorrecta")