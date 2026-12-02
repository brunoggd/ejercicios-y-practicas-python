def precio_final():
    precio=int(input("Ingrese el precio neto del producto: "))
    impuestos=int(input("Ingrese el impuestos del producto: "))
    precio_final=precio+impuestos
    return precio_final
precios=precio_final()
   
print("El precio del producto más los impuestos es: ",precios)
input("Presione ENTER para finalizar")



    
