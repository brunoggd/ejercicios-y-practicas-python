tareas={"lunes":"lavar la ropa","miercoles":"Comprar pan","viernes":"Ir al gimnasio"}



while True:
    dia=input("Ingrese el día que quiera verificar: ").lower()
    if dia.isalpha()==False:
        print("Por favor, ingrese un día válido.")
        continue
    else:
        if dia in tareas:
            print(f"Tienes que {tareas[dia]}")
            break
        else:
            print("No tienes ninguna tarea :)")
            break
