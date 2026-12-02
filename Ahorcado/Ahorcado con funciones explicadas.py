                    #FUNCIONES

#pedir_letra():
#  - Pide al usuario que ingrese una letra y la devuelve.
def pedir_letra():
    caracter = input("ingrese una letra: ")
    return caracter

#enmascarar(palabra):
#  - Crea una lista que representa la palabra oculta.
#  - Muestra la primera letra real y reemplaza el resto con asteriscos (*).
def enmascarar(palabra):
    longitud = len(palabra)
    mascara = []
    for indice in range(longitud):
        if indice == 0:
            mascara.append(palabra[indice])
        else:
            mascara.append('*')
    return mascara

#quitar_intentos(intentos):
#   - Resta 1 a la cantidad de intentos y la devuelve.
def quitar_intentos(intentos):
    return intentos - 1

#buscar_letra(letra, palabra, mascara, estado):
#  - Recorre la palabra original.
#   - Si encuentra la letra ingresada, la reemplaza en la máscara.
#   - Devuelve 'estado', que indica si se encontró la letra o no.
def buscar_letra(letra, palabra, mascara, estado):
    i=0
    while(i < len(palabra)):
        if(letra==palabra[i]):
            estado=True
            mascara[i]=palabra[i]        
        i = i + 1   
    return estado

#checkear(mascara):
#   - Verifica si todavía quedan asteriscos en la máscara.
#   - Si no hay más '*', el jugador adivinó toda la palabra (gana).
def checkear(mascara):
    gano= True
    existe = '*' in mascara
    if(existe== True):
        gano = False
    return gano


                #VARIABLES INICIALES
palabra = "Zapatilla"
intento = 5
mascara = enmascarar(palabra)
    

                #BUCLE PRINCIPAL DEL JUEGO

#Mientras queden intentos:
#1. Muestra la palabra parcialmente adivinada.
#2. Pide una letra al jugador.
#3. Llama a buscar_letra() para ver si la letra está en la palabra.
#4. Si no está, descuenta un intento.
#5. Verifica si se ganó el juego.
#6. Si se gana, muestra “Winnnn!!” y termina.
#7. Si no, muestra cuántos intentos quedan.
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
