#Practica1-datos un txt
def  crear_archivo():
    nombre = input("Escribe tu nombre:")
    grupo = input("Escribe tu grupo:")
    promedio = input("Escribe tu promedio:")
    #Abre los archivos y guardalos
    archivo = open("datos.txt", "a")
    archivo.write(nombre + "," + grupo + "," + promedio + "\n")
    archivo.close()

print("Datos guardaddos en datos.txt")
def leer_archivo():
    #Practica2-Mostrar datos
    archivo = open("datos.txt", "r")
    contenido = archivo.read()
    archivo.close()

    print("datos guardados:")
    print(contenido)
print("1.crear archivo")
print("2.leer archivo")
opcion=int(input("Introduce tu opcion(1/2)"))
if opcion==1:
    crear_archivo()
else:
    leer_archivo()