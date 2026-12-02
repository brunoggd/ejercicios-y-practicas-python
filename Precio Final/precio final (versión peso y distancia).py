peso=int(input("Ingrese el peso del paquete (en KG): "))
distancia=int(input("Ingrese la distancia (en KM): "))
costo_base=peso*5+distancia*2

if peso > 20:
    costo_base=costo_base+(costo_base*0.15)
    
if distancia > 500:
    costo_base=costo_base+(costo_base*0.10)

print(costo_base)


