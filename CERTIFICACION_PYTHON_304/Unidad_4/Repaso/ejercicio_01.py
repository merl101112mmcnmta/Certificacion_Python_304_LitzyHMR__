"""GENERANDO UNA EXCEPCION ---AQUI COLOCAR EL NOMBRE COMPLETO DEL ALUMNO---"""
def  convertir(texto):
    try:
        return int(texto)
    except ValueError:
        return"NO SE PUEDE CONVERTIR, NO ES UN NUMERO"
print(convertir("ocho"))
print(convertir("8"))