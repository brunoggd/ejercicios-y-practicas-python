largo=float(input("Ingrese el largo de la pileta: "))
ancho=float(input("Ingrese el ancho de la pileta: "))
profundidad=float(input("Ingrese la profundidad de la pileta: "))
volumen=largo*ancho*profundidad
litros=volumen*1000
costo_litro=int(input("Establezca el precio por litro: "))
costo_total=litros*costo_litro
print("El costo para llenar la pileta es: ", costo_total)
input("Presione ENTER para salir")
