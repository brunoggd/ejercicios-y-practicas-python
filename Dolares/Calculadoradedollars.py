capital=float(input("Ingrese la cantidad de pesos argentinos: "))
valor_dolar=float(input("Ingrese el valor del dolar (Hoy): "))
dolares=capital/valor_dolar
dolares_redondeado=round(dolares, 2)
print("Puedes comprar", dolares_redondeado, "dolares")
input("Presione ENTER para finalizar")


