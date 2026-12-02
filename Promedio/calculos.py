def ingresar_numeros():
    nros=int(input("Ingrese número/s: "))
    return nros

def verificador():
    verificacion=input("Desea calcular el promedio?: ").lower()
    return verificacion

def redondear(promedio):
    promedio_redondeado=round(promedio, 2)
    return promedio_redondeado

def finalizar():
    fin=input("Presione ENTER para finalizar")
    exit()

