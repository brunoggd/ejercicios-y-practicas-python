def calcular_cuadrados(lista_nums):
    for i in lista_nums:
        num_cuadrado=i**2
        lista_nums_cuadrados.append(num_cuadrado)
    return lista_nums_cuadrados

lista_nums=[1,2,3,4,5]
lista_nums_cuadrados=[]
num_cuadrado=0

lista_final=calcular_cuadrados(lista_nums)

print(f"Los cuadrados de la lista {lista_nums} son: {lista_final}")
