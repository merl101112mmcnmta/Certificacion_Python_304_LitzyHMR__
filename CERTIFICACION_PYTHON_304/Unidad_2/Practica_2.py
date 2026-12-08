alumno=[]
promedio=[]
cantidad=int(input("¿cuantos alumnos quieres ingresar?:"))
for i in range(cantidad):
    nombre=(input("ingresa el nombre de el alumno:"))
    promedio = float(input("Promedio de" + nombre +":"))
    alumno.append(nombre)
    promedio.append(promedio)

promedio_bajo=promedio[0]
promedio_alto = promedio[0] 
for contador in promedio:
    if contador < promedio_bajo:
        promedio_bajo = contador
    elif contador > promedio_alto:
        promedio_alto = contador
    print("EL PROMEDIO MAS ALTO ES",promedio_alto)
    print("EL PROMEDIO MAS ALTO ES",promedio_bajo)