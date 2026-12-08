def convertir_a_metros(texto):
    try:
        centimetros = float(texto)
    except ValueError:
        print("Dato inválido")
    else:
        print(centimetros / 100)

convertir_a_metros("250")
convertir_a_metros("dos")