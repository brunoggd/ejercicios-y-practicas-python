def ingresar_opciones():
    while True:
        opcion=input("Ingrese nombres/cosas para sortear: ")
        if not opcion.replace(" ", "").isalpha():
            print("Error! Debes ingresar nombres o cosas!")
        else:
            return opcion

def ingresar_pregunta():
    while True:
        pregunta=input("Ingrese la pregunta: ").lower()
        if not pregunta:
            print("Error! La pregunta no puede estar vacía")
        elif not pregunta.replace(" ", "").replace("¿", "").replace("?", "").isalpha():
            print("Error! No debes ingresar  símbolos o números")
        else:
            return pregunta

def agregar(opcion):
    while True:
        opciones.append(opcion)
        return opciones

def verificador():
    verificacion=input("[ Desea pasar al sorteo? ]: ").lower()
    return verificacion

def resultado_sorter(opciones):
    resultado=random.choice(opciones)
    return resultado

def finalizar():
    fin=input("Presione ENTER para finalizar")
    exit()

opciones=[]
pregunta=''
verificacion=''
i=0

import random

pregunta=ingresar_pregunta()
while True:
    opcion=ingresar_opciones()
    opciones=agregar(opcion)
    i=i+1

    if i>=3:
        verificacion=verificador()

    if verificacion=="si":
        resultado=resultado_sorter(opciones)
        print(f"{pregunta} : {resultado}")
        finalizar()
    elif verificacion=="no":
        continue
            
        
                                
    
