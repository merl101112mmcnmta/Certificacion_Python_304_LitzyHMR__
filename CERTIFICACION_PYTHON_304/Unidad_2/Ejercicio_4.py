#El mapa del tesoro
mapa=[
    [".",".",".","."],
    [".",".","x","."],
    [".",".",".","."],
    [".",".",".","."]
]
filas=len(mapa)
columnas=len(mapa)
#Recoriendo la matriz con ciclos animados
#Ciclo externo para manejar filas(i)
for i in range(filas):
#Ciclo externo para manjar filas(j)
    for j in range(columnas):
        #Verificamos si encontramos el tesoro
        if mapa[i][j]=="x":
            print(f"mapa encontrado en la posicion[{i}][{j}]")