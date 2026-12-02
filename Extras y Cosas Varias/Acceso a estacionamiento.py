espacio_disponible=False
suscripcion_activa=False

espacio_disponible=input("Hay espacio disponible en el estacionamiento? (si/no): ").lower()
if espacio_disponible=="si":
    espacio_disponible=True
else:
    espacio_disponible=False

suscripcion_activa=input("El vehículo tiene una suscripción activa? (si/no): ").lower()
if suscripcion_activa=="si":
    suscripcion_activa=True
else:
    suscripcion_activa=False

if espacio_disponible==True and suscripcion_activa==True:
    print("Proceda")
elif espacio_disponible==True and suscripcion_activa==False:
    print("No puede ingresar porque no tiene una suscripción activa")
elif espacio_disponible==False and suscripcion_activa==True:
    print("No puede ingresar porque no hay espacio disponible")
else:
    print("No puede ingresar porque no hay espacio disponible y no tiene una suscripción activa")