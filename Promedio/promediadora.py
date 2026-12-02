import calculos

lista_nums=[]
promedio=0
n=0
verificacion=''

while True:
    nros=calculos.ingresar_numeros()
    lista_nums.append(nros)
    n=n+1

    if n>=1:
        verificacion=calculos.verificador()

    if verificacion=="si":
        promedio=sum(lista_nums)/len(lista_nums)
        promedio_redondeado=calculos.redondear(promedio)
        print(F"El promedio de los números ingresados es: {promedio_redondeado}")
        calculos.finalizar()
    if verificacion=="no":
        continue
