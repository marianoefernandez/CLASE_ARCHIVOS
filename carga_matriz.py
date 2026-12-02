

#Cada alumno es una fila
#Cada trimestre es una columna

def cargar_alumnos(cantidad_alumnos:int,cantidad_trimestres:int = 3):
    matriz = []
    for fil in range(cantidad_alumnos):
        alumno = []
        print(f"CARGANDO AL ALUMNO {fil + 1}")
        for col in range(cantidad_trimestres):
            #pedir_dato
            nota_trimestre = input(f"Ingrese la nota del trimestre {col + 1}: ")
            alumno.append(nota_trimestre)
        matriz.append(alumno)

    return matriz

matriz_alumnos = cargar_alumnos(7,3)
print(matriz_alumnos)
