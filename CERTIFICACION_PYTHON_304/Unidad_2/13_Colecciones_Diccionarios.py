#Creando un diccionario
persona={
    "Nombre":"Litzy",
    "Edad":15,
    "Profesion":"Programador",
    "Estudiante":False
}
print(persona)
#Accediendo a un valor en especifico
print(persona["Edad"]) 
#SE puede usar el metodo get()
#Es util por no marca error si el valor no existe
print(persona.get("Profecion"))
#Modificar un valor existente 
persona["Nombre"]="Amanda"
print(persona["Nombre"])
#Agregar un par(clave:valor)
persona["Ciudad"]="Cecy ranch"
print(persona)
#Recorre un diccionario con un bucle