sensacion = " "
temperatura=int(input("Ingrese la temperatura: "))

while temperatura > 0:
    if temperatura > 35:
            print("La temperatura es EXTREMA, TIRALE AGUA")
            break        
    if temperatura > 26 <= 35:
            print("La temperatura es CALIDA")
            break
    if temperatura > 15 <= 25:
            print("La temperatura es TEMPLADA")
            break
    if temperatura > 5 <= 14:
            print("La temperatura es FRIA")
            break
    if temperatura < 4:
            print("La temperatura es HELADA, HAGA ALGO POR FAVOR")
            break

input("Presione ENTER para finalizar")
