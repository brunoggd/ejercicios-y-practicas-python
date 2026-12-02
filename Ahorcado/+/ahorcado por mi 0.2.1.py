palabra="Hola" #PRIMERO FUNCIONES DESPUÉS PARAMETROS(VARIABLES)
intentos=5

def mascara(palabra): #SE PUEDEN TOMAR EN CUENTA MÁS VARIABLES ADEMÁS DE PALABRA
    longitud=len(palabra)
    mascara=[]#SI METO VARIABLES SUPUESTAMENTE "GLOBALES" EN FUNCIONES, SÓLO APLICARAN EN LA FUNCIÓN Y NO SERÁN GLOBALES
    for letra in range (longitud):
        mascara.append("_")
        mascara=mascara(palabra)
        mascara[0]=palabra[0]
        return mascara
        print(mascara)

def pedir_letra():
    caracter=input("Ingrese una letra: ")
    return caracter

def identificador(palabra):
    mode=False
    i=0
    while(i<longitud):
        if caracter==mascara[i]:
            mode=True
            mascara[i]=palabra[i]
            print("correcto!")

def quitar_intentos(intentos):
    return intentos-1

def intentos_actuales(intentos):
    return intentos
    print("Te quedan: ", intentos, "intentos")

def victoria_conseguida(mascara):
    if mascara==palabra:
        print("Ganaste!")

def perdiste(mascara):
    if mascara!=palabra:
        print("Perdiste!")


 













