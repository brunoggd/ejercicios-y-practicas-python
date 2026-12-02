palabra=input("Ingrese una palabra: ").lower()
longitud=len(palabra)
vocal=["a","e","i","o","u"]
cantidades=["La cantidad de A es:","La cantidad de E es:","La cantidad de I es:","La cantidad de O es:","La cantidad de U es:"]
vocales=["a","e","i","o","u"]
a=0
e=0
i=0
o=0
u=0

for x in range(len(palabra)):
    for y in range(len(vocal)):
        if palabra[x]==vocal[y]:
            if palabra[x]=="a":
                a=a+1
            elif palabra[x]=="e":
                e=e+1
            elif palabra[x]=="i":
                i=i+1
            elif palabra[x]=="o":
                o=o+1
            elif palabra[x]=="u":
                u=u+1

print("La cantidad de carácteres de la palabra", palabra, "es:", longitud)
print(cantidades[0], a)
print(cantidades[1], e)
print(cantidades[2], i)
print(cantidades[3], o)
print(cantidades[4], u)
                       
input("Presione ENTER para finalizar")
exit()


    

        
    
    
        

        
        
    
    
    
    
