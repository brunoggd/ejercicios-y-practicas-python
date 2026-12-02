from modulo import funciones

tarea=''
tareas=[]
rta=''
verificacion=''
i=0

while True:
    tarea=funciones.ingresar_tareas()
    tareas.append(tarea)
    i=i+1

    if i >= 1:
        rta=funciones.gestionar()

        if rta=="no":
            verificacion=funciones.verificar_tareas_completadas(tareas)
        elif rta=="si":
            continue
