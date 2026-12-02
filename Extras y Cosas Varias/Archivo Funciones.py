archivo=open("Archivo1.txt","w")
# archivo=open("Archivo1.txt","a") si queremos agregar al archivo sin borrar lo que ya tiene
# Abrimos el archivo en modo escritura (w), si no existe lo crea, si existe lo sobreescribe
# Si queremos agregar al archivo sin borrar lo que ya tiene, usamos a en vez de w

# Escribiendo en el archivo

escrito=input("Escribe lo que sientas (ahre): ")
archivo.write(escrito)

# Transformándolo en una lista

archivo=open("Archivo1.txt","r") # Abrimos el archivo en modo lectura
contenido=archivo.read().split()
print(contenido) # Comprobando que salió bien

# Eliminando algo del archivo

escrito_a_eliminar=input("Escribe lo que quieras eliminar: ")
contenido.remove(escrito_a_eliminar)
archivo=open("Archivo1.txt","w") # Abrimos el archivo en modo escritura para sobreescribirlo
archivo.write(" ".join(contenido) + "\n") # Unimos la lista en un string y lo escribimos de nuevo,
                                          # agregamos un salto de línea al final para que quede bien ordenado :) 

# archivo=open("Archivo1.txt","r") # Abrimos el archivo en modo lectura (r)
# contenido_modificado=archivo.read().split() # Leemos el archivo y lo transformamos en una lista de nuevo
# print(contenido_modificado) # Comprobando que salió bien, otra vez jaj
# ESTE PASO ES OPCIONAL, EL RESULTADO ES EL MISMO HACIENDO LO DE ARRIBA

print(contenido)

# Cerrando el archivo
archivo.close()

