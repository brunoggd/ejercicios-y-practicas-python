# Solicita al usuario que ingrese una temperatura en grados Celsius
# y convierte esa entrada de texto a un número entero
temperatura = int(input("Ingresar temperatura en °C: "))

# Se inicializa la variable 'sensacion' como una cadena vacía
sensacion = ''

# Se inicializa la variable 'alerta' como False (sin alerta por defecto)
alerta = False

# Comienza la evaluación de la temperatura

# Si la temperatura es mayor a 35 grados:
if temperatura > 35:
    # Se asigna la sensación "Extrema"
    sensacion = "Extrema"
    # Se activa la alerta
    alerta = True
else:
    # Si la temperatura está entre 26 y 35 grados inclusive:
    if temperatura > 25:
        # Se considera "Cálido"
        sensacion = "Cálido"
        alerta = False
    else:
        # Si está entre 15 y 25 grados inclusive:
        if temperatura > 14:
            # Se considera "Templado"
            sensacion = "Templado"
            alerta = False
        else:
            # Si está entre 4 y 14 grados inclusive:
            if temperatura > 3:
                # Se considera "Frío"
                sensacion = "Frío"
                alerta = False
            else:
                # Si es menor de 4 grados:
                # Se considera "Heladas"
                sensacion = "Heladas"
                # Se activa la alerta por frío extremo
                alerta = True           

# Si la alerta está activada, imprime un mensaje de atención junto con la sensación
print(sensacion)
if alerta == True:
    print('Atencion!!!')
