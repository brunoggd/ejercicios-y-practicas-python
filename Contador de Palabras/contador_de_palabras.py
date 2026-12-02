def ingresar_frase():
    frase=input("Ingrese una frase: ")
    return frase

def calcular_cant_palabras(frase):
    longitud_frase=len(cant_palabras)
    return longitud_frase

def dividir(cant_palabras): 
    cant_palabras=frase.split()
    palabras_filtradas=[palabra for palabra in cant_palabras if len(palabra) > 1]
    return palabras_filtradas                                       #lista          # elemento de la lista

cant_palabras=0
frase=ingresar_frase()
palabras_filtradas=dividir(cant_palabras)
palabras_filtradas_cant=len(palabras_filtradas)
print(f"La cantidad de palabras de la frase [ {frase} ] es: {palabras_filtradas_cant}")
