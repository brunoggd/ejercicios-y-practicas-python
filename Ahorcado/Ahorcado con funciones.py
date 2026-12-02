def pedir_letra():
    caracter = input("ingrese una letra: ")
    return caracter

def enmascarar(palabra):
    longitud = len(palabra)
    mascara = []
    for indice in range(longitud):
        if indice == 0:
            mascara.append(palabra[indice])
        else:
            mascara.append('*')

    return mascara

def quitar_intentos(intentos):
    return intentos - 1

def buscar_letra(letra, palabra, mascara, estado):
    i=0
    while(i < len(palabra)):
        if(letra==palabra[i]):
            estado=True
            mascara[i]=palabra[i]        
        i = i + 1   
    return estado

def checkear(mascara):
    gano= True
    existe = '*' in mascara
    if(existe== True):
        gano = False
    return gano

palabra = "Zapatilla"
intento = 5
mascara = enmascarar(palabra)
    
while(intento > 0):
    
    print('Palabra: ', mascara)
    letra = pedir_letra()
    estado = False
    estado = buscar_letra(letra, palabra, mascara, estado)
    if(estado==False):
        intento = quitar_intentos(intento)

    ganaste = checkear(mascara)
    if ganaste:
        print('Winnnn!!')
        break
        
    

    print('Nro de intentos: ', intento)
