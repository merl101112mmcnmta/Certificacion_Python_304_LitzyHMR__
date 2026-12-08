#Cadenas y concatenacion con (+)
cadena1= 'hola'
cadena2= 'Mundo'
multilineas="""Esto es una cadena
de varias lineas"""
print(cadena1 + cadena2)
#Cadenas y repeticion
eco="ja"*3
print(eco)
#Cambiar una cadena de minuscula a mayuscula
tu_nombre="Litzy"
print(tu_nombre.upper())
#Cambiar una cadena de mayuscula a minuscula
print(tu_nombre.lower())
#Remplazar texto en una cadena
frase="Me gusta programacion"
print(frase.replace("programacion","ingles"))
#Formato de cadenas(F-String)
edad=15
nombre="Litzy"
mensaje=f"Hola, me llamo\n{nombre}\ny tengo\n{edad} años"
print(mensaje)
#Contar los caracteres de una cadena
texto=  "¡Felicidaces por aun continuar en el CECY!!!"
cantidad_caracteres=len(texto)
print(cantidad_caracteres)
#Comprobar si un texto contiene una palabra
oracion="Aprender python es divertido"
if"lidie" in oracion:
    print("Encontrado")
else:
    print("No esta")
#Valida contenido de una cadena
nlista="litzy"
print(nlista.isalpha())
print(nlista.isdigit())