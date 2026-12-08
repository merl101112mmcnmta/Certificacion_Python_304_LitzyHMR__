#Litzy Hailin
#Ejemplo con x crea un archivo nuevo, si el archivo 
# ya existe se genera un error
try:
   with open("asisten.txt", "x", encoding="utf-8") as archivo:
      archivo.write("Hola queridos alumnos del 304\n")
      archivo.write("Es un placer gragramar con hustedes")
      print("archivo creado")
except FileExistsError:
    print("El archivo ya existe")