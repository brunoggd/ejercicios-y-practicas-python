#jugadores={"Messi":"Inter de Miami","Julián Alvarez":"Atletico de Madrid","Paredes":"La Roma","De Paul":"Atletico de Madrid"}
#print(jugadores)

jugadores=[{"Jugador":"Messi","Club":"Inter de Miami","Rendimiento":"50%"},
                       {"Jugador":"Julián Alvarez","Club":"Atletico de Madrid","Rendimiento":"150%"},
                       {"Jugador":"Rodrigo De Paul","Club":"Atletico de Madrid","Rendimiento":"120%"}]

#for clave in jugadores:
#    for claves in clave:
#        print(claves)

"""print("Jugadores: ")
for players in jugadores:
    print(">", players["Jugador"])

print("Clubes donde juegan: ")
for clubes in jugadores:
    print(">", clubes["Club"])

print("Rendimiento en partidos: ")
for rendimiento in jugadores:
    print(">", rendimiento["Rendimiento"])"""

"""auto={"Año":"2023","Módelo":"Corven"}
auto.update({"Color":"Rojo"})
print(auto)"""

pelicula={"Titulo":"Matrix","Director":"Wachowski","Año":"1999"}

pelicula["Género"]="Ciencia Ficción"

pelicula["Duración"]="1 Hora 36 Minutos 10 Segundos"

pelicula["Año"]="2000"

duracion_eliminada=pelicula.pop("Duración")

print() #aire

pelicula.setdefault("Rating", "8.7")
print("Nombre de la película:", pelicula["Titulo"])
print("Director:", pelicula["Director"])
print("Año en el que se estrenó:", pelicula["Año"])
print("Puntuación del público:", pelicula["Rating"])

#pelicula.setdefault("Rating", "8.7")
"""print()
for objetos in pelicula:
    print(objetos,":","[",pelicula.get(objetos), "]")
print()
for clave,valor in pelicula.items():
    print(f"{clave} : {valor}")"""

info_claves=pelicula.keys()
info_valores=pelicula.values()

print()
print("Claves:")
print()
for claves in info_claves:
    print(">","[",claves,"]","<")

print()
print("Valores:")
print()
for valores in info_valores:
    print(">","[",valores,"]","<")

print()
print("Resumen:")
print("Cantidad de claves: ", len(info_claves))
print("Duración Eliminada: ", duracion_eliminada)
print("Rating: ", pelicula["Rating"])
