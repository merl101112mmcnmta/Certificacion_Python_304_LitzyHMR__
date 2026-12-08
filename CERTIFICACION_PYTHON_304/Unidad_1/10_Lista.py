try:
    alumnos = ["Ivan", "Pedro", "Amanda", "Ivonne", "Sherlin",]
    calificaciones = [10, 9, 8, 10, 9]
    print("Alumnos con indice par:")
    for i in range(len(alumnos)):
        if i % 2 == 0: # 0,2,4 son pares
            print(f"Indice {i} -> {alumnos[i]} - Calificacion: {calificaciones[i]}")

except IndexError:
    print("Este indice no existe")