carrito=[]
n_producto=int(input("Ingresa el numero de producto"))
for i in range(n_producto):
    producto=input("Ingresa el producto a tu carrito")
    carrito.append(producto)
print("Lista creada correctamente")
carrito[0]="Barritas"
print(carrito[0])
print(carrito[1])
print(carrito)