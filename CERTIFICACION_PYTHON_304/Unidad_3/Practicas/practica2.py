#Practica2-Mostrar datos
archivo = open("datos.txt", "r")
contenido = archivo.read()
archivo.close()

print("datos guardados:")
print(contenido)