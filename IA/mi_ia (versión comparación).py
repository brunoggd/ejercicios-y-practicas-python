def ingresar_pregunta():
    while True:
        pregunta=input("Pregunta: ").lower()
        if not pregunta:
            print("Error! La pregunta no puede estar vacía")
        elif not pregunta.replace(" ", "").replace("¿", "").replace("?", "").isalpha():
            print("Error! No puedes ingresar números o símbolos")
        else:
            return pregunta.replace("¿", "").replace("?", "")

def flexibilizar(pregunta):
    cant_palabras=pregunta.split()
    opciones_filtradas=[palabra for palabra in cant_palabras if len(palabra) > 1]
    return opciones_filtradas

def responder(opciones_filtradas):
    respuesta=random.choice(opciones_filtradas)
    return respuesta
    
def verificador():
    verificacion=input("Desea ingresar otra pregunta?: ").lower()
    return verificacion

def finalizar():
    fin=input("Presione ENTER para finalizar")
    exit()

import random

pregunta=''
while True:
    pregunta=ingresar_pregunta()    
    opciones_filtradas=flexibilizar(pregunta)
    respuesta=responder(opciones_filtradas)
    print(f"Mí respuesta es: {respuesta}")
    verificacion=verificador()

    if verificacion=="no":
        fin=finalizar()
    elif verificacion=="si":
        continue
    
