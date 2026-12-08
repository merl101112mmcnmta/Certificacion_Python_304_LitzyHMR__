#Entrada
nombre=input("nombre del producto:" )
precio= float(input("precio del producto:" ))
cantidad = int(input("cantidad:" ))

#Proceso
total = precio * cantidad # como el 10*20 = 200 del pizarron

#Salida
print("\n--- Ticket de venta ---")
print(f"producto: {nombre}")
print(f"total a pagar: ${total}")