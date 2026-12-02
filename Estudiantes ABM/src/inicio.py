estudiantes=[]
archivo=open("data.txt","w")
i=0
verificador=""
datos=["Nombre","Edad","Carrera","Legajo"]
print("Ingrese los siguientes datos del alumno/s:")
for dato in datos:
    print("[",dato,"]")

while True:
    ingresar_estudiantes=input("> ")
    archivo.write(ingresar_estudiantes)
    estudiantes.append(ingresar_estudiantes)
    i=i+1
    if i>=4:
        verificador=input("Desea ingresar otro alumno? (SI/NO): ").lower()
        i=0
    if verificador=="si":
        continue
    elif verificador=="no":
        print("Data del alumno/s:")
        for alumno in estudiantes:
            print(">",alumno)
        archivo.close()
        break