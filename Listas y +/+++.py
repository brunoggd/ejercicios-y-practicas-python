lista_nombres=["César","Ana","Diego","Juan","Lucas","Maria"]
print(lista_nombres[3])

palabra="martes"
mascara=[]
intentos=5


while intentos < 5:
    letra=input("ingrese una letra: ")
    mode=False
    i=0
for i in palabra:
    if(i==palabra[0]):
        mascara.append(i)
        mode=True
        i=i+1
    else:
            mascara.append("_")
            print(mascara)
