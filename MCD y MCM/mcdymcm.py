def ingresar_nro1():
    while True:
        try:
            num_1=int(input("Ingrese un número: "))
            return num_1
        except:
            print("Error! Debe ingresar un número.")

def ingresar_nro2():
    while True:
        try:
            num_2=int(input("Ingrese otro número: "))
            return num_2
        except:
            print("Error! Debe ingresar un número.")

def calcular_mcd(num_1,num_2):
    while num_2 != 0: #cuando sea 0 significa que num_1 ya no tiene más divisiones disposibles y es el MCD
        resto=num_1 % num_2
        num_1=num_2
        num_2=resto
        mcd=num_1
    return mcd

def calcular_mcm(num_1,num_2,mcd):
    mcm=(num_1*num_2)//mcd #se usa // para que el resultado de la división sea un número entero
    return mcm

def finalizar():
    fin=input("[ Presione ENTER para finalizar ]")
    exit()

num_1=ingresar_nro1()
num_2=ingresar_nro2()
resto=0

mcd=calcular_mcd(num_1,num_2)
mcm=calcular_mcm(num_1,num_2,mcd)

print(" ")
print(f"> El Máximo Común Divisor (MCD) de ( {num_1} y {num_2} ) es: [ {mcd} ]")
print(" ")
print(f"> El Mínimo Común Multiplo (MCM) de ( {num_1} y {num_2} ) es: [ {mcm} ]")
print(" ")
finalizar()
        
