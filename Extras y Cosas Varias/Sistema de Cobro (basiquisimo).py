precio=0
total=0

while True:
    precio=int(input("Ingrese el precio del producto/s: "))
    total=total+precio
    verificacion=input("Termino de ingresar los productos? (si/no): ").lower()
    if verificacion=="si":
        if total>10000:
            descuento=(total*10)/100
            total=total-descuento
            print(f"El total a pagar es ${total}")
            break
        else:
            print(f"El total a pagar es ${total}")
            break
    else:
        continue