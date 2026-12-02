palabra=str("Hola")
guia=[]
intentos=5
long=len(palabra)

def ingresar_letra():
    letra=input("Ingrese una letra: ")
    mode=False
    i=0
    return letra

def guia(palabra,guia):
    for i in palabra:
        if(i==palabra[0]):
            guia.append(i)
        else:
            guia.append("_")
        return guia

def verificador(palabra,letra,guia):
    if (letra==palabra[i]):
        mode=True
        i=i+1
        print("Correcto!")
    else:
        print("Incorrecto!")
        intentos=intentos-1














