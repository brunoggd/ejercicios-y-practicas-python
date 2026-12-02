print("=================================================")
print("C O N C E S I O N A R I A - B U E N O S - C A R")
print("=================================================")

def ingresar_periodo():
    periodo=int(input("Ingrese el período que desea registrar: "))
    return periodo

def ingresar_autos_vendidos():
    autos_vendidos=int(input("Ingrese los autos vendidos por el vendedor: "))
    return autos_vendidos

def ingresar_valor_autos(autos_vendidos):
    valor_autos=int(input("Ingrese el valor de los autos vendidos: "))
    total=valor_autos*autos_vendidos
    return total

def verificador_bono(total):
    bono=False #PRE ESTABLECIDO EN FALSE PARA QUE AUN NO OBTENGA NADA
    if total <= 50000:
        bono=False
        print("[!] El vendedor no cumple los requisitos mínimos para percibir el bono [!]")
    if 50000 < total < 500000:
        bono=True
        print("[!] El vendedor cumple los requisitos mínimos para percibir el bono [!]")
    if total > 500000:
        bono=True
        print("[!] El vendedor ha conseguido un Auto 0KM por sus espectaculares ventas [!]")
    return bono

def finalizar():
    fin=input("Presione ENTER para finalizar")
    exit()
    
dias=0
periodo=ingresar_periodo()
total_autos_vendidos=0 #ALMACENA PROGRESIVAMENTE LOS AUTOS QUE SE HAN VENDIDO
total_ventas=0 #ALMACENA Y SUMA  CADA OPERACION DE TOTAL REALIZADA (  total=valor_autos*autos_vendidos )

while dias<periodo:
        autos_vendidos=ingresar_autos_vendidos()
        total=ingresar_valor_autos(autos_vendidos)
        total_autos_vendidos=total_autos_vendidos+autos_vendidos
        total_ventas=total_ventas+total
        dias=dias+1

if dias==periodo:
    print("La cantidad de autos vendidos son: ", total_autos_vendidos)
    print("Sus resultados son: ", total_ventas, "en ventas totales")
    posible_recompensa=verificador_bono(total_ventas)
    fin=finalizar()


 
    

