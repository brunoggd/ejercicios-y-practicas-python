def sumar ():
    nro1=int(input("Ingrese un número: "))
    nro2=int(input("Ingrese otro número: "))
    suma=int(nro1+nro2)
    return suma

def restar():
    nro1=int(input("Ingrese un número: "))
    nro2=int(input("Ingrese otro número: "))
    resta=int(nro1-nro2)
    return resta

def dividir():
    nro1=int(input("Ingrese un número: "))
    nro2=int(input("Ingrese otro número: "))
    division=int(nro1/nro2)
    return division

def multiplicar():
    nro1=int(input("Ingrese un número: "))
    nro2=int(input("Ingrese otro número: "))
    multiplicacion=int(nro1*nro2)
    return multiplicacion

def salir():
    salir=input("Presione ENTER para finalizar")
    exit()

def verificador(rta):
    verificacion=True
    if rta > 5:
        verificacion=False
        print("El número ingresado no corresponde a ninguna de las operaciones posibles")
        return verificacion

def pedir_numero():
    rta=int(input("                         Ingrese una opción: "))
    return rta

print("===================================================")
print("◈ |[ C A L C U L A D O R A     B U E N A R D A ]| ◈")
print("===================================================")

opciones=["1) Sumar", "2) Restar", "3) Dividir", "4) Multiplicar", "5) Salir"]
for opciones in opciones:
    print(opciones)

try:
    rta=pedir_numero()
except:
    print("El caracter ingresado no corresponde a ninguna de las operaciones posibles")   
   

verificacion=True


while(True):
    if rta==1:
        suma=sumar ()
        print("El resultado es: ",suma)
            
    elif rta==2:
        resta=restar()
        print("El resultado es: ",resta)
            

    elif rta==3:
        division=dividir()
        print("El resultado es: ",division)
            

    elif rta==4:
        multiplicacion=multiplicar()
        print("El resultado es: ",multiplicacion)

    elif rta==5:
        salir()
        
    verificacion=verificador(rta)
    salir()

