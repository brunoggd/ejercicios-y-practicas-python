estudiantes_cumpleaños={"Bruno":"1/1","Martin":"2/2","Tomas":"3/3","Santiago":"4/4"}
estudiantes=estudiantes_cumpleaños.keys()
fechas_cumpleaños=estudiantes_cumpleaños.values()
fecha_actual=input("Ingrese la fecha actual (día/mes): ")

for estudiante in estudiantes:
    for fechas in fechas_cumpleaños:
        if fecha_actual==fechas:
            if estudiantes_cumpleaños[estudiante]==fecha_actual:
                print("Feliz cumpleaños!",estudiante)
            break
    else:
        print("============================================\nNadie cumple años hoy debido a que esa fecha \nno coincide con ninguna ya existente\n============================================")
        break

