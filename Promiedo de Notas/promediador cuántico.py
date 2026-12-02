cant_notas=0
suma_notas=0

nombre_apellido_alumno=input("Ingrese el nombre y el apellido del alumno/a: ").lower()
materia=input("Ingrese la materia a evaluar: ").lower()
nota_minima_aprobar=int(input("Ingrese la nota mínima con la que se aprueba la materia: "))
limite=int(input("Ingrese la cantidad de notas a promediar: "))

while cant_notas < limite:
    nota=int(input("Ingrese la nota del alumno/a: "))
    suma_notas=suma_notas+nota
    cant_notas=cant_notas+1

if cant_notas == limite:    
    promedio=suma_notas/cant_notas
    promedio_redondeado=round(promedio, 2)
    print("El promedio del alumno",nombre_apellido_alumno,"en",materia,"es: ", promedio_redondeado)

if promedio_redondeado < nota_minima_aprobar:
    print("El alumno", nombre_apellido_alumno, "no aprueba: ", materia)

if promedio_redondeado >= nota_minima_aprobar:
    print("El alumno", nombre_apellido_alumno, "aprueba: ", materia)

    input("Presione ENTER para finalizar")


    

           
