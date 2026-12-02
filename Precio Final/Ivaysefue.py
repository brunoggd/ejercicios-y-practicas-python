precio_neto=float(input("Ingrese el precio neto de su producto: "))
valor_iva=int(input("Ingrese el valor del IVA que quiera usar: "))
iva=(precio_neto*valor_iva)/100
precio_final=precio_neto+iva
precio_final_redondeado=round(precio_final, 2)

print("El precio final del producto es: ", precio_final_redondeado)
input("Presione ENTER para finalizar")
