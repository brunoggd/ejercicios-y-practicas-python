recetas={"torta":["huevos","harina","dulce de leche"],
         "pizza":["harina","tomate","queso"],
         "hamburguesas":["carne picada","pan","mayonesa"]}

ingredientes=input("Ingrese los ingredientes: ").lower().split(",")

if ingredientes in recetas.values():
    print(f"Puede hacer: {[receta for receta, ingredientes_receta in recetas.items() if set(ingredientes) >= set(ingredientes_receta)]}")
else:
    print("No hay recetas que se\nadecuen a los ingredientes\nque ingresaste :(")
