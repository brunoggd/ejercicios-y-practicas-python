pelicula={"titulo":"Matrix","director":"Wachowski","anio":1999}
print(f"Diccionario Inicial: {pelicula}")
print()

pelicula["genero"]="Ciencia Ficcion"
print(f"Diccionario con GENERO agregado: \n {pelicula}")
print()

pelicula["duracion"]=136
print(f"Diccionario con DURACION agregada: \n {pelicula}")
print()

pelicula["anio"]=2000
print(f"Diccionario con AÑO agregado: \n {pelicula}")
print()

duracion_eliminada=pelicula.pop("duracion")
print(f"Duración Eliminada: \n {duracion_eliminada}")
print()

pelicula.setdefault("rating", 8.7)
print(f"Diccionario con RATING agregado: \n {pelicula}")
print()

print("Pares Clave:Valor")
for clave,valor in pelicula.items():
    print(f"{clave}:{valor}")
print()

info_claves=pelicula.keys()
print(F"Claves: \n {list(info_claves)}")
print()

info_valores=pelicula.values()
print(f"Valores: \n {list(info_valores)}")
print()

print("Resumen:")
cant_claves=len(info_claves)
print(f"La cantidad de claves es: {cant_claves}")
print(f"La duración eliminada fue: {duracion_eliminada}")
print(f"El rating de la película es: {pelicula["rating"]}")