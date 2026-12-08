for texto in("12","doce"):
    print(f"Entrada:{texto}")
    try:
        numero = int(texto)
        print(f"Convertidor: {numero}")
    except ValueError:
        print("No  se pudo convertir")
    print("Fin del intento")