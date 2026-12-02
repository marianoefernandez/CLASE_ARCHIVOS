from archivos import *
from salidas import mostrar_lista_diccionarios,mostrar_matriz
from funciones import codificar_dato

#JSON
#1.Leer un archivo .json
# lista_usuarios = leer_json("usuarios.json")
# mostrar_lista_diccionarios(lista_usuarios,"USUARIOS","ERROR AL LEER LA LISTA")

#2.Guardar un archivo .json

# alumnos = [
#     {"nombre": "Santiago", "apellido": "Pérez", "legajo": 10001, "carrera": "Ingeniería en Sistemas", "anio": 1, "nota_final": 8.5},
#     {"nombre": "Martina", "apellido": "Gómez", "legajo": 10002, "carrera": "Administración", "anio": 2, "nota_final": 9.0},
#     {"nombre": "Lucas", "apellido": "Rodríguez", "legajo": 10003, "carrera": "Ingeniería en Sistemas", "anio": 3, "nota_final": 7.0},
#     {"nombre": "Valentina", "apellido": "Fernández", "legajo": 10004, "carrera": "Contador Público", "anio": 1, "nota_final": 8.0},
#     {"nombre": "Mateo", "apellido": "López", "legajo": 10005, "carrera": "Diseño Gráfico", "anio": 2, "nota_final": 6.5}
# ]

# guardar_json("alumnos_2.json",alumnos)

#EJEMPLO FINAL --> Actualizar una lista de usuarios
#1. LEO EL JSON
# lista_usuarios = leer_json("usuarios.json")

# #2.Creo un nuevo usuario --> DANDO DE ALTA UN NUEVO USUARIO
# usuario =     {
#         "nombre_usuario": "admin_utn",
#         "clave": codificar_dato("mariano123"),
#         "rol": "administrador"
#     }

# #3.Guardar ese usuario a la lista
# lista_usuarios.append(usuario)

# #4.Actualizo al archivo los datos modificados (persista la informacion en el archivo)
# guardar_json("usuarios.json",lista_usuarios)

#CSV

#LEER CSV MATRIZ
matriz_ventas = leer_csv_matriz("ventas_octubre.csv")
mostrar_matriz(matriz_ventas,"MATRIZ VENTAS")
print(matriz_ventas)

#GUARDAR CSV MATRIZ
#Ene  Feb  Mar  Abr  May
# matriz_ventas = [
#     [120, 115, 130, 125, 140],  # Alfajor
#     [ 85,  90,  80,  95, 100],  # Gaseosa
#     [ 60,  55,  65,  70,  75],  # Agua
#     [ 45,  50,  40,  48,  55],  # Papas fritas
#     [ 90,  85,  95, 100, 105],  # Chicles
#     [ 30,  35,  28,  32,  38],  # Cigarrillos
#     [ 75,  70,  80,  78,  85],  # Galletitas
#     [110, 105, 120, 115, 125],  # Chocolate
#     [ 25,  30,  22,  27,  33],  # Café
#     [ 50,  45,  55,  52,  60],  # Caramelos
# ]

# guardar_csv_matriz("Enero,Febrero,Marzo,Abril,Mayo","ventas_meses.csv",matriz_ventas)

#LEER CSV Y CONVERTIRLO EN UNA LISTA DE DICCIONARIOS

# lista_alumnos = leer_csv_alumnos("alumnos.csv")
# mostrar_lista_diccionarios(lista_alumnos,"ALUMNOS","NO HAY ALUMNOS")

# lista_alumnos = [
#     {"nombre": "Julián", "apellido": "Acosta", "dni": 42815370, "edad": 22, "domicilio": "Av. Pavón 1430 Avellaneda", "nota_final": 7.75},
#     {"nombre": "Micaela", "apellido": "Benítez", "dni": 44210658, "edad": 19, "domicilio": "Ameghino 512 Avellaneda", "nota_final": 9.25},
#     {"nombre": "Franco", "apellido": "Medina", "dni": 41093827, "edad": 24, "domicilio": "Mitre 2210 Sarandí", "nota_final": 5.00},
#     {"nombre": "Abril", "apellido": "Herrera", "dni": 43657201, "edad": 20, "domicilio": "Sarmiento 87 Wilde", "nota_final": 8.50},
#     {"nombre": "Ignacio", "apellido": "Castro", "dni": 40712948, "edad": 25, "domicilio": "Av. Galicia 1745 Piñeyro", "nota_final": 6.00},
#     {"nombre": "Milagros", "apellido": "Vargas", "dni": 44890312, "edad": 19, "domicilio": "Brandsen 403 Gerli", "nota_final": 9.75},
#     {"nombre": "Thiago", "apellido": "Molina", "dni": 42530184, "edad": 21, "domicilio": "Dorrego 1190 Lanús", "nota_final": 4.50},
#     {"nombre": "Rocío", "apellido": "Ortiz", "dni": 43178265, "edad": 20, "domicilio": "Bynon 650 Avellaneda", "nota_final": 7.00},
#     {"nombre": "Gonzalo", "apellido": "Silva", "dni": 41567023, "edad": 23, "domicilio": "Av. Agüero 908 Villa Domínico", "nota_final": 6.25},
#     {"nombre": "Paula", "apellido": "Rojas", "dni": 44035789, "edad": 19, "domicilio": "Montes de Oca 321 Wilde", "nota_final": 8.00},
#     {"nombre": "Ezequiel", "apellido": "Núñez", "dni": 40398561, "edad": 26, "domicilio": "Ituzaingó 1544 Lanús", "nota_final": 3.75},
#     {"nombre": "Carolina", "apellido": "Morales", "dni": 42967410, "edad": 21, "domicilio": "Lambaré 233 Avellaneda", "nota_final": 9.00},
#     {"nombre": "Matías", "apellido": "Giménez", "dni": 41820937, "edad": 22, "domicilio": "Av. Mitre 3120 Sarandí", "nota_final": 5.50},
#     {"nombre": "Julieta", "apellido": "Luna", "dni": 43402576, "edad": 20, "domicilio": "Chacabuco 765 Dock Sud", "nota_final": 7.50},
#     {"nombre": "Federico", "apellido": "Cabrera", "dni": 40654218, "edad": 25, "domicilio": "Lafayette 118 Avellaneda", "nota_final": 6.75},
#     {"nombre": "Antonella", "apellido": "Ríos", "dni": 44678903, "edad": 19, "domicilio": "Defensa 1402 Gerli", "nota_final": 10.00},
#     {"nombre": "Maximiliano", "apellido": "Ferreyra", "dni": 42241605, "edad": 22, "domicilio": "Oyuela 590 Wilde", "nota_final": 4.00},
#     {"nombre": "Brenda", "apellido": "Domínguez", "dni": 43925148, "edad": 20, "domicilio": "Av. Belgrano 875 Avellaneda", "nota_final": 8.25},
#     {"nombre": "Leandro", "apellido": "Peralta", "dni": 41136792, "edad": 24, "domicilio": "Pasco 1366 Lanús", "nota_final": 6.50},
#     {"nombre": "Daiana", "apellido": "Aguirre", "dni": 43049827, "edad": 21, "domicilio": "Estévez 457 Villa Domínico", "nota_final": 7.25},
# ]
# guardar_csv_alumnos("Nombre,Apellido,DNI,Edad,Domicilio,Nota Final","alumnos_2.csv",lista_alumnos)