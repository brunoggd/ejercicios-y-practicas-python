print("=================================================")
print("             |[ A H O R C A D O ]|")
print("=================================================")
print("Adivina la palabra secreta, dispones de 5 intentos, buena suerte!")

def ingresar_letra():
    letra=input("Ingrese una letra: ").lower()
    return letra

def esconder_guia(palabra):
    guia=[]
    long=len(palabra)
    for i in range(long):
        if i==0:
            guia.append(palabra[i])
        else:
            guia.append("_")
    return guia

def progreso(palabra, letra, guia):
  i=0
  mode=False
  for i in range(len(palabra)):
    while i < long:
        if letra==palabra[i]:
            mode=True
            guia[i]=palabra[i]
            print("Correcto!")
        i=i+1
    return guia, mode #DEVOLVER GUÍA Y MODE PARA SABER EL ESTADO DE LA PALABRA Y SI ACERTASTE O NO
        
def quitar_intentos(intentos):
    print("Incorrecto!")
    return intentos-1
    
def chequear_victoria(palabra,guia):
    victoria=palabra==''.join(guia)
    return victoria

def determinar_derrota(intentos):
    if intentos==0:
        print("Perdiste!", "La palabra secreta era: ", palabra)
        finalizar()

def finalizar():
    fin=input("Presione ENTER para finalizar")
    exit()
    return fin

def brindar_pista(intentos,palabra):
    if intentos==1:
        return print("PISTA: Hay una letra [", palabra[4], "] en la palabra!")


palabra="Python"
intentos=5
guia=esconder_guia(palabra)
long=len(palabra)

while intentos > 0:
    print("Palabra: ", guia)
    letra=ingresar_letra()
    mode=False
    posible_victoria=True #NI IDEA LO PUSE ACA Y ANDUVO 
    guia, mode=progreso(palabra,letra,guia) #LA FUNCION PROGRESO TAMBIEN INTERFIERE CON EL MODE
    

    if mode==False:
        intentos=quitar_intentos(intentos)
        print("Te quedan", intentos, "Intentos!")
        pista=brindar_pista(intentos,palabra)
       
    if posible_victoria==chequear_victoria(palabra,guia):
        print("Palabra: ", guia)
        print("Ganaste!","La palabra secreta era: ", palabra)
        finalizar()
    else:
        derrota=determinar_derrota(intentos)

 
    
                
