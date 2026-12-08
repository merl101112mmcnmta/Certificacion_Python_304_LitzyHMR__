"""Demuestra como crear, vereficar y eliminar un archivo"""
import os 
from tempfile import TemporaryDirectory
#Crea una carpeta temporal que se limpia al salir del bloque with
with TemporaryDirectory() as carpeta:
    #Construye la ruta de borrador.txt dentro de la carpeta temporal
    ruta=os.path.join(carpeta,"borrador.txt")
    #E l modo x crea un archivo nuevo y evita sobreescribirlo
    with open(ruta, "x", encoding="utf-8")as archivo:
        archivo.write("Prueva de eliminacion")
    #exist()Comprueva si si la ruta exists e isfile
    #si el archivo existe
    print("Existe", os.path.exists(ruta))
    print("Es archivo", os.path.isfile(ruta))
    #El bloque with open() ya cerro el archivo ahora se puede eliminar
    os.remove(ruta)
    print("Aun existe", os.path.exists(ruta))