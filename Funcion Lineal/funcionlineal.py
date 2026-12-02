def ingresar_valores(a, b, c):
    a=int(input("Ingrese un valor A: "))
    b=int(input("Ingrese un valor B : "))
    c=int(input("Ingrese un valor C: "))
    return a, b, c

def calculo():
    y=x**2
    y=y+2
    return y

a=0
b=0
c=0
valor=ingresar_valores(a,b,c)

for x in range(3):
    print(calculo())

