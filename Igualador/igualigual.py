n1=int(input("Ingrese un número: "))
n2=int(input("Ingrese otro número: "))

while n1 != n2:
    if n1 > n2:
        n1= n1 - n2
    elif n1 < n2:
        n2= n2 - n1
    print(f"[ Número 1: ({n1}) Número 2: ({n2}) ]")

print("Los números han sido igualados")


