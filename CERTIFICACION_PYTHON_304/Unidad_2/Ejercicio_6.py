tabla =[
    ["Nombre","Edad","Calificacion"],
    ["Litzy",15,9.0],
    ["Amanda",16,8.0],
    ["Sherlin",16,7.0],
    ["Maria",15,9.0],
    ["Cecilia",15,8.0],
    ["Ivan",16,9.0],
    ["Ivonne",16,9.0],
    ["Pedro",17,8.0],
    ["Nora",16,7.0],
    ["Sofia",16,6.0],
 ]
filas = len(tabla)
columnas = len(tabla[0])

buscar_alumno = input("ingresa el nombre del alumno:")
for i in range(filas):
    for j in range(columnas):
        if  j == 0 and tabla[i][j] == buscar_alumno:
            print(f"alumno encontado en la posicion = [{i}][{j}]")