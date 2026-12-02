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

lista_nums=[]
promedio=0
n=0
verificacion=''

while True:
    nros=ingresar_numeros()
    lista_nums.append(nros)
    n=n+1

    if n>=1:
        verificacion=verificador()

    if verificacion=="si":
        promedio=sum(lista_nums)/len(lista_nums)
        promedio_redondeado=redondear(promedio)
        print(F"El promedio de los números ingresados es: {promedio_redondeado}")
        finalizar()
    if verificacion=="no":
        continue
