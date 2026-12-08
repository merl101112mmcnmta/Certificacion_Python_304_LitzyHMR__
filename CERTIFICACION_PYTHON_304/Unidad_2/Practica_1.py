def calcular_promedio(*calificaciones):
    return sum(calificaciones)/ len(calificaciones)
cali1 = float(input("escribe la calificacion1 :"))
cali2 = float(input("escribe la calificacion2 :"))
cali3 = float(input("escribe la calificacion3 :"))
cali4 = float(input("escribe la calificacion4 :"))
print(calcular_promedio(cali1, cali2, cali3, cali4))