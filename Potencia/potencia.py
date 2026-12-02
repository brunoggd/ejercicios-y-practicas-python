#1) ingresar un numero
#2) preguntar si no quiere ingresar más números
#3) mostrar el número y el resultado de ese número potenciado

def ingresar_numero():
    while True:
        try:
            numero=int(input("Ingrese un número: "))
            return numero
        except:
            print("Error! Debes ingresar un número!")

def ingresar_potencia():
    while True:
        try:
            potencia=int(input("Ingrese la potencia que le desea aplicar al número: "))
            return potencia
        except:
            print("Error! Debes ingresar una potencia!")

def potenciar(numero,potencia):
    resultado=numero**potencia
    return resultado

def verificar_calculos():
    while True:
            verificacion=input("Desea ingresar otro número?: ").lower()
            if verificacion == "si" or verificacion == "no":
                return verificacion
            else:
                print("Error! Debes ingresar SI o NO")
                continue

def finalizar():
    fin=input("Presione ENTER para finalizar")
    exit()

numeros=[]
resultados=[]
n=0

print("=================================================")
print("          |[ P O T E N C I A D O R A ]|")
print("=================================================")

while True:
    numero=ingresar_numero()
    numeros.append(numero)
    potencia=ingresar_potencia()
    resultado=potenciar(numero,potencia)
    resultados.append(resultado)
    n=n+1
    if n>=3:
        verificacion=verificar_calculos()
        if verificacion=="si":
            continue
        elif verificacion=="no":
            print(" ")
            print("Los números ingresados fueron: ")
            for x in numeros:
                print(f"> [{x}]")
            print("Las potencias de los números ingresados son: ")
            for y in resultados:
                    print(f"> [{y}]")
        print(" ")
        finalizar()


       
        

