palabra = "Zapatilla"
intento = 5
longuitud = len(palabra)
mascara = []
for elemento in range(longuitud):
    mascara.append('*')

mascara[0]=palabra[0]

    
while(intento > 0):
    
    print('Palabra: ', mascara)
    letra = input("Ingrese una letra: ")
    estado = False
    i=0
    while(i < longuitud):
        if(letra==palabra[i]):
            estado=True
            mascara[i]=palabra[i] 
        
        i = i + 1
    if ''.join(mascara) == palabra:
            print('ganaste!!!')
            break
        



        
    if(estado==False):
        intento = intento -1
        print("Incorrecto!")

    print('Nro de intentos: ', intento)
