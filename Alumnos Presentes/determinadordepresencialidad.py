alumnos_totales=int(input("Ingrese la cantidad de alumnos totales del aula: "))
alumnos_presentes=int(input("Ingrese la cantidad de alumnos presentes: "))
presentes_reales=(alumnos_presentes/alumnos_totales)*100
presentes_reales_redondeado=round(presentes_reales, 0)



print("El porcentaje de alumnos presentes en su clase es: ",presentes_reales_redondeado, "%")
input("Presione ENTER para finalizar")
