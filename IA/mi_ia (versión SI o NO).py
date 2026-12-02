def ingresar_pregunta():
    while True:
        pregunta=input("Pregunta: ").lower()
        if not pregunta:
            print("Error! La pregunta no puede estar vacía")
        elif not pregunta.replace(" ", "").replace("¿", "").replace("?", "").isalpha():
            print("Error! No puedes ingresar números o símbolos")
        else:
            return pregunta

def responder(opciones):
    respuesta=random.choice(opciones)
    return respuesta
    
def verificador():
    verificacion=input("Desea ingresar otra pregunta?: ").lower()
    return verificacion

def finalizar():
    fin=input("Presione ENTER para finalizar")
    exit()

import random

pregunta=''
opciones=["Si","No"]
while True:
    pregunta=ingresar_pregunta()    
    respuesta=responder(opciones)
    print(respuesta)
    verificacion=verificador()

    if verificacion=="no":
        fin=finalizar()
    elif verificacion=="si":
        continue
    
