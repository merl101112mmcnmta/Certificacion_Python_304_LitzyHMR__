def convertir_minutos_a_horas(minutos):
    """convierte minutos a horas"""
    return minutos/60
try:
    minutos = float(input("ingresa los minutos:"))
    if minutos<0:
        raise ValueError("los minutos no pueden ser negativos.")
    horas = convertir_minutos_a_horas(minutos)
except ValueError as e:
    print(f"Error: Dato no valido. {e} por favor ingresa un numero.")
except Exception as e:
    print(f"ocurrio un error: {e}")
else:
    print(f"{minutos} minutos son {horas:.2f} horas.")
finally:
    print("programa finalizado. gracias por su atencion.")