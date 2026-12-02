def calcular_presentismo(dias_laborales, salario_minimo):
    presentismo=0
    if dias_laborales >= 20:
        presentismo=salario_minimo*0.05
    return presentismo

def calcular_porcentaje_ventas(ventas):
    if ventas < 500000:
        porcentaje_ventas=ventas*0.10
    elif 500000 <= ventas <= 700000:
        porcentaje_ventas=ventas*0.15
    elif 700000 <= ventas <= 900000:
        porcentaje_ventas=ventas*0.18
    elif ventas > 900000:
        porcentaje_ventas=ventas*0.25
    return porcentaje_ventas
        
def calcular_antiguedad(antiguedad,salario_minimo):
    if 5 <= antiguedad < 8:
        suma_antiguedad=salario_minimo*0.05
    elif antiguedad==8:
        suma_antiguedad=salario_minimo*0.07
    elif 8 < antiguedad < 10:
        suma_antiguedad=salario_minimo*0.15
    elif antiguedad==15:
        suma_antiguedad=salario_minimo*0.30
    elif antiguedad > 15:
        suma_antiguedad=salario_minimo*0.40
    else:
        suma_antiguedad=0
        print("[!] El empleado/a", nombre,"no cumple con la antiguedad mínima [!]")
    return suma_antiguedad

def redondear(porcentaje_ventas, suma_antiguedad):
    porcentaje_ventas_redondeado=round(porcentaje_ventas, 2)
    antiguedad_redondeada=round(suma_antiguedad, 2)
    return porcentaje_ventas_redondeado, antiguedad_redondeada

def sumar(presentismo, porcentaje_ventas_redondeado, antiguedad_redondeada,salario_minimo):
    total=presentismo+porcentaje_ventas+suma_antiguedad+salario_minimo
    return total

print("=================================================")
print("   |[ S U E L D O S      E M P L E A D O S ]|")
print("=================================================")

total=0
salario_minimo=200000
nombre=input("Ingrese el nombre del empleado/a: ")
dias_laborales=int(input("Ingrese los días trabajados: "))
ventas=int(input("Ingrese las ventas realizadas: "))
antiguedad=int(input("Ingrese la antiguedad: "))

presentismo=calcular_presentismo(dias_laborales, salario_minimo)
porcentaje_ventas=calcular_porcentaje_ventas(ventas)
suma_antiguedad=calcular_antiguedad(antiguedad,salario_minimo)
porcentaje_ventas_redondeado, antiguedad_redondeada=redondear(porcentaje_ventas, suma_antiguedad)
total=sumar(presentismo, porcentaje_ventas,antiguedad_redondeada,salario_minimo)

print("El sueldo total de", nombre,"es: ",total)



