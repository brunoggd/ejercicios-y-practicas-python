nombres=[]
nombre=''
verificador=''
i=0

while True:
    nombre=input("Ingrese un nombre: ")
    nombres.append(nombre)
    i=i+1

    if i >= 3:
        verificador=input("Desea ingresar más nombres? (SI/NO): ").lower()

    if verificador=="si":
        continue

    elif verificador=="no":
        if len(nombres) < 5:
            print(nombres)
            break
        else:
            print("El largo de la lista es mayor a 5")
            break
