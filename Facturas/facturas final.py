def ingresar_factura():                                                                         
    factura=input("Ingrese el producto/s comprados: ")          
    return factura

def monto_decompra():
    while True:#bucle para que si te equivocas te deje ingresar otra vez hasta ingresar el valor indicado
        try:
            monto=float(input("Ingrese el monto de la compra: "))
            return monto
        except:
            print("Error! Debes ingresar un monto de dinero.")

def determinar_tipode_compra():
    while True:
        tipo_compra=input("Ingrese el tipo de compra: ").lower()
        if tipo_compra in ["gastronomia","bienes y servicios generales","servicios"]:
            return tipo_compra
        else:
            print("Error! Tipo de compra inválido. Intente nuevamente.")

def calcular_monto_iva(monto,tipo_compra):
    if tipo_compra=="gastronomia":
        monto_iva=monto*0.15
    elif tipo_compra=="bienes y servicios generales":
        monto_iva=monto*0.21
    elif tipo_compra=="servicios":
        monto_iva=monto*0.27
    else:
        print("Error! Tipo de compra inválido.")
        monto_iva=0
    return monto_iva

def redondear_iva(monto_iva):
    iva_redondeado=round(monto_iva, 2)  #redondea el monto del iva a solo dos decimales, por ejemplo, de (10.3412) pasaria a (10.34) con esta función
    return iva_redondeado

def sumar_total_1compra(monto,iva_redondeado):
    total=monto+iva_redondeado #suma los totales de UNA compra
    return total

def sumar_montos(monto,monto_total,iva_total,iva_redondeado): #suma los totales de las compras y el iva
    monto_total=monto_total+monto
    iva_total=iva_total+iva_redondeado
    return monto_total, iva_total

def salir():
    fin=input(" [ Presione ENTER para finalizar ] ")
    exit()

def terminar_calculos():
    verificacion=input("Desea finalizar los calculos de los productos?: ").lower()
    return verificacion

def redondear_totales(monto_total,iva_total):   #redondea los totales obtenidos
     totales=monto_total+iva_total
     totales_redondeados=round(totales, 2)
     return totales_redondeados
    

def mostrar_resultados(factura,total,iva_redondeado):
    print("El total de la factura por compra de",factura,"es: ",total)
    print("El monto del IVA es: ", iva_redondeado)
    

print("==================================================")
print("|[ F A C T U R A D O R A      M I L E N A R I A ]|")
print("==================================================")

monto_total=0
iva_total=0
compras=["Tipos de Compra:","1) Gastronomia","2) Bienes y Servicios Generales","3) Servicios"]
opciones=["Opciones:","1) Si", "2) ENTER para ingresar otro producto"]
verificacion=''

while True:
    factura=ingresar_factura()
    monto=monto_decompra()

    for compra in compras:
        print(compra)

    tipo_compra=determinar_tipode_compra()
    monto_iva=calcular_monto_iva(monto,tipo_compra)
    iva_redondeado=redondear_iva(monto_iva)
    total=sumar_total_1compra(monto,iva_redondeado)
    monto_total, iva_total=sumar_montos(monto,monto_total,iva_total,iva_redondeado)
    totales_redondeados=redondear_totales(monto_total,iva_total)
    mostrar_resultados(factura,total,iva_redondeado)

    for opcion in opciones:
        print(opcion)

    verificacion=terminar_calculos()

    if verificacion=="si":
        print("El total de todas las compras es: ",totales_redondeados)
        salir()




    






