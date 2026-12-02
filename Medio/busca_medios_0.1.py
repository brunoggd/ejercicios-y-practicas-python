lista=[25,30,40,50,60,70,80]
        #   0   1   2   3   4    5
ind_1=0
ind_2=0


longitud=len(lista)
resto=longitud%2

#print(resto)

ind_1=int((longitud-1)/2)
if resto==0:
    print(int(lista[ind_1]+lista[int(ind_1+1)]))
    print("par")
else:
    print(lista[int(ind_1+0.5)]) #Imprime la media de una lista impar
    print("impar")


