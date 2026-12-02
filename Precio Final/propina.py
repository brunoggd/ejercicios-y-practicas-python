monto_total=int(input("Ingrese el monto total: "))
rta=input("Desea agregar una propina?: ")

if rta=="si":
    propina=int(input("Ingrese la propina que desea entreagar: "))
    monto_total=monto_total+propina
    print(monto_total)

else:
    print(monto_total)

