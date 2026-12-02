intentos=5
palabra=str("Argentina")
guia=[]
long= len(palabra) #PARA SABER LA CANTIDAD DE CARACTERES

print("=================================================")
print("             |[ A H O R C A D O ]|")
print("=================================================")
print("Adivina la palabra secreta, dispones de 5 intentos, buena suerte!")

for x in range (long):
    guia.append("_")

guia[0]=palabra[0]

while(intentos > 0): #SIGNIFICA QUE TODAVÍA TENÉS INTENTOS

    print("palabra: ", guia)
    letra=input("ingrese una letra: ").lower() 
    mode=False 
    i=0 #ESTO ES EL INDICE DE LA PALABRA Y LA GUIA 
    while(i<long):
        if(letra==palabra[i]):
            mode=True#PARA VERIFICAR SI LE PEGASTE O NO
            guia[i]=palabra[i]
            print("correcto!")
            print("Intentos: ", intentos)
            
        i=i + 1 #AUMENTO DEL INDICE 

    if ''.join(guia)==palabra:
            print("Felicidades, has ganado!")
            print("La palabra secreta era: ", palabra)
            input("Presiona Enter para salir")
            break


    if(mode==False): 
            intentos=intentos - 1
            print("incorrecto!")

            print("Intentos restantes: ", intentos)

    if intentos == 0:                                                               #1) SI EL JUGADOR SE QUEDA SIN INTENTOS...
        " ".join(guia) !=palabra                                              #2) Y LA PALABRA QUEDA INCOMPLETA...
        print("perdiste! La palabra era: ", palabra)          #3)PERDIÓ!     

    if intentos ==3:
        print("Tip: Hay 2 letras A en la palabra, la primera ya esta colocada!")
            
                    
                   



                
            
    
 
       
       
         
        

    
