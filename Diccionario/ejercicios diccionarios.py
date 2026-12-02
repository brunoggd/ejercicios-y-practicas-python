auto={"marca":"Ford","modelo":"K", "anio":1999}
print(auto)

libro=dict(titulo="la Oscuridad de los Colores",autor="Martin Blasco",anio=2021)
print(libro)

lista_luis=[("nombre","luis"),("edad",35)]
luis_diccionario=dict(lista_luis)
print(luis_diccionario)

modelo=auto["modelo"]
print(f"Modelo: {modelo}")

pais=auto.get("pais","Argentina")
print(pais)

auto["anio"]=2022
print(f"Año modificado: {auto["anio"]}")

del libro["autor"]

modelo_eliminado=auto.pop("modelo")
print(f"Modelo elimiando: {modelo_eliminado}")

verificacion="titulo" in libro
print(verificacion)

for clave in auto:
    print(f"> {clave}")

for clave,valor in auto.items():
    print(clave,valor)

claves=auto.keys()
print(f"Claves otra vez por si no te cansaste aún: {claves}")

valores=auto.values()
print(f"Valores ananana: {valores}")

pares=auto.items()
print(pares)

auto.update({"anio":2025,"color":"azúl"})

cubos={x: x**3 for x in range(1,6)}
print(cubos)

libro.setdefault("editorial","desconocida")
print(libro)

estudiantes={"nombre":"Bruno","edad":18,"nota":6}
print(estudiantes)
estudiantes["edad"]=int(input("Ingrese la edad modificada: "))
estudiantes.pop("nota")
estudiantes.setdefault("promedio")
estudiantes["nota"]=[]

limite_notas=int(input("Ingrese el límite de notas: "))
i=0
while i < limite_notas:
    notas=int(input("Ingrese la nota/s del alumno: "))
    estudiantes["nota"].append(notas)
    i=i+1
    if i < limite_notas:
        verificacion=input("Desea ingresar otra nota? (si/no): ").lower()
    if verificacion=="no":
        break   
    if verificacion=="si":
        continue 

promedio=sum(estudiantes["nota"]) / limite_notas
promedio_redondeado=round(promedio,2)
estudiantes["promedio"]=promedio_redondeado
print(estudiantes)
nota_eliminada=int(input("Ingrese la nota que desea eliminar: "))
estudiantes["nota"].remove(nota_eliminada)
print(estudiantes) 
