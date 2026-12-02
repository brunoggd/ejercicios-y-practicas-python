numeros=["1","2","3","4","5","6"]

if len(numeros) < 5:
    print(numeros)

elif len(numeros)==5:
    lista_modificada=numeros.pop(1)
    lista_modificada=numeros
    print(lista_modificada)

elif len(numeros) > 5:
    lista_modificada=numeros.pop(-1)
    lista_modificada=numeros
    print(lista_modificada)





    
