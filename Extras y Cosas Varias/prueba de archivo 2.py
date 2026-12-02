def finalizar():
    fin=input("Presione ENTER para finalizar")
    exit()
    
archivo=open("archivo.txt","a")
while True:
    ingresar_cosas=input("Ingresa cosas variadas: ")
    archivo.write(ingresar_cosas + "\n")
    verificacion=input("Desea ingresar más cosas? (SI/NO): ").lower()
    if verificacion=="si":
        continue
    else:
        archivo=open("archivo.txt","r")
        contenido=archivo.read().split()
        for cosas in contenido:
            print(cosas)
        break
archivo.close()
finalizar()