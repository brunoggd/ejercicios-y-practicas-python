def ingresar_tareas():
    tarea=input("Ingrese una tarea: ").lower()
    return tarea

def gestionar():
    while True:
        rta=input("Desea seguir agregando tareas? (SI/NO): ").lower()
        if not rta.isalpha():
            print("Error! Debes ingresar SI o NO!")
        else:
            return rta

def verificar_tareas_completadas(tareas):
    while True:
        print("Tareas:")
        for tarea in tareas:
            print(">",tarea)
        verificacion=input("Escribe el nombre de la tarea que completaste (OK si ya marcaste las completadas): ").lower()
        if verificacion in tareas:
            tareas.remove(verificacion)
            continue
        elif verificacion=="ok":
            print("Tareas Restantes:")
            for tarea in tareas:
                print(">",tarea)
            finalizar()
        elif verificacion=="ninguna":
            finalizar()
        elif tareas==[]:
            print("No tienes tareas!")
            finalizar()
        else:
            print("Error! El nombre no corresponde a ninguna de las tareas!")
            continue
        return verificacion, tareas

def finalizar():
    fin=input("Presione ENTER para finalizar")
    exit()

tarea=''
tareas=[]
rta=''
verificacion=''
i=0

while True:
    tarea=ingresar_tareas()
    tareas.append(tarea)
    i=i+1

    if i >= 3:
        rta=gestionar()

        if rta=="no":
            verificacion=verificar_tareas_completadas(tareas)
        elif rta=="si":
            continue

