datos=[]
nombre_posible=''
busqueda_apellido=''
while True:
    alumnos={}
    nombre=input("Ingrese el nombre del alumno: ").lower()
    alumnos["Nombre"]=nombre
    apellido=input("Ingrese el apellido del alumno: ").lower()
    alumnos["Apellido"]=apellido
    datos.append(alumnos)
    rta=input("Desea ingresar más nombres?: ").lower()
    if rta=="si":
        continue
    elif rta=="no":
        print(datos)
    busqueda=input("Desea buscar un nombre en específico?: ").lower()
    if busqueda=="si":
        nombre_posible=input("Ingrese el nombre a buscar: ").lower()
        encontrado=False
        for alumnos in datos:
            if nombre_posible==alumnos["Nombre"]:
                print("Alumno: ",nombre_posible)
                encontrado=True
        if not encontrado:
            print("No existe!")
        busqueda_apellido=input("Desea buscar algún apellido en específico?: ").lower()
        if busqueda_apellido=="si":
            apellido_posible=input("Ingrese el apellido a buscar: ").lower()
            apellido_encontrado=False
            for alumnos in datos:
                if apellido_posible==alumnos["Apellido"]:
                    print("Apellido del Alumno: ",apellido_posible)
                    apellido_encontrado=True
            if not apellido_encontrado:
                print("No existe este apellido!")
        elif busqueda_apellido=="no":
            print("Rompimo")
        break


