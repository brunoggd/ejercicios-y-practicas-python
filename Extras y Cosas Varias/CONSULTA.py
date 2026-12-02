#print = imprimir y que muestre lo que escribas dentro de " " aparece en pantalla
#el tipo de dato string es para cadenas de texto

print("hola buenos dias")
type(56) # muestra el valor escrito

#el tipo de dato int es para numeros enteros

#   int(input("ingrese un numero: "))

#   float(input()

#el tipo de valor booleano es aquellos de True o False


#Comentario se refiere al ## no aparece en pantalla 

##

#"""con""" probando con " " " no sale el mensaje en pantalla"""

#tambien la funcion print sirve para operaciones

print (1 + 1)# Muestra 2

#Variables son cajas donde guardas y modificas info. Escribir las varibles correctamente

resultado = 12 + 24

print(resultado)


#por que se llaman variables: porque lo que contenga la caja puede modificarse al almacenar un nuevo valor

edad = 30

print(edad) # se va a mostrar 30
edad = 31

print(edad) # se va a mostrar 31

#regla de identificador son nombres. vimos ident de variables
#no se puede poner ---
#xq es importante si no seguimos las reglas va a tirar error


#Tipos de Datos

#dif tipos de datos
#utilizamos los (ints) y cadenas de (strings)

print(2 + 2) #muestra 4

print("hola" + "mundo") #muestra hola mundo

print("2" + "2") #muestra 22

print("hola" + " " + "mundo")

a = "33"

b = "79"

print(a + b) # muestra 3379 = caso contrario si no ponemos comillas a una varible lo va a tomar como error

#ingreso de datos con la funcion input: esta funcion es para que el usuario escriba alguna informacion



nombre = input("cual es tu nombre? ")

print("hola " + nombre)

#lo que se ingrese se guarda como texto
#si queremos trabajar con numeros debemos convertirlo en una funcion como int() o float()

edad = int(input("¿cuantos años tenes? "))
print(edad + 1) #ahora si suma correctamente

#la funcion int es para una variable de numero entero 67
#y la funcion float es para una funcion de numero 40.7

#tipo de dato booleano donde uno es True o False 

#-----------------------------------------------------------------------


#las varibles son modificables

nombre = "luca"
nombre = "pepe"
nombre = "juan"

numero = 10
numero += 1
numero += 6
print(numero)

#agregando el + antes del = se suma 

nombre = "joda"
bienvenida = "hola" + nombre + "¿como estas?"

print(bienvenida)

#agregando una f a una variable o a un texto se modifica
#el tipo de dato que hayas escrito dentro del texto

nombreCompleto = "lautaro tora"

#definiendo una variable con snake

nombre_completo = "juan panlo"

#concatenar con +

bienvenida = "hola" + "¿como estas?"

#concatenar con f-strings
nombre= True
bienvenida = f"hola {nombre_completo} ¿como estas?"

# operadores de pertenencias (in / not in)



#DATOS COMPUESTOS: #

#contienen datos simples

#lista: conj de datos

lista = ["hola" , "pablo" , "ia" , 3.12]

print(lista[0]) #se cuenta desde el 0 al 9 donde el 0 es el primer
#elemento de la lista y el primer indice seria el primer elemento
# hola es el 1er elemento y es el indice 0 

#tuplas: ig a las listas se usan () las tuplas no se pueden modificar

tupla = ["hola" , "pablo" , "ia" , 3.12]

#el conjunto no podes entrar al indice. Y cuando sean datos duplicados no entran a la variable
#no se puede almacenar datos dup y no accede a elementos por indice
conjunto = {"lu" , "pe" , "ura" , 90.8 , True}
#el tipo de dato (dict)

diccionario = {
    "1" : "lau", # 1 -> clave(key) lau -> valor
    "2" : "azc"
}
print(diccionario["1"])

#OPERADORES ARITMETICOS
# suma + a + b = 12
# resta - a - b = 3
# mult o prod * a * b = 9
# division a / b = 2
# modulo a % b = 0 el resto de la division
# exponente ** b**a=1000
# division baja devuelve entero de div b//a=2

#OPERADORES DE COMPARACION
# == igual que
# != es distinto de
# < es menor
# <= menor igual que
# > es mayor que
# >= es mayor o igual que

contraseña_almacenada = "juanpepito"

contraseña_escrita = input("ingrese la contraseña: ")

print(contraseña_almacenada == contraseña_escrita)

#CONDICIONALES: codigos donde dice si es True se ejecuta
# y si es False no se va a ejecutar

if edad >= 18:
    print("pasa")
#si es true se ejecuta el codigo
    #si es false no se ejecuta
    #se debe salir del codigo para seguir el codigo en else
    
else:
    print("no pasas")
print("peron") # esto es una oracion aparte

ingreso_mensual = 81000
gasto_mensual = 80000
if ingreso_mensual - gasto_mensual < 10000:
    if gasto_mensual < 7000:
        print("deficit")
    elif ingreso_mensual - gasto_mensual > 3000:
        print("estas bien")
    else:
        print("cuidadito estas gastando mucho flaco")

elif ingreso_mensual > 1000: #es una condicion donde si no se cumple
    #va a a ir al else 

    print("estas bien en latam")

else:
    ("sos pobre")

#cumplir dos condiciones al mismo tiempo un if anidado en otro if

#OPERADORES LOGICOS

#and
resultado1 = True & True  #devuelve True -> si las 2 son V
resultado2= False & True #devuelve Falso
resultado3 = True & False #devuelve Falso 
resultado4 = False & False #devuelve Falso

#or
resultado5 = True | True # devuelve True 
resultado6 = False | True #devuelve True 
resultado7= True | False #devuelve True
resultado8 = False | False # devuelve False -> devuelve falso si las condiciones is las dos son falsas 

#not
resultado9 = not True # devuelve falso
resultado10 = not False # devuelve true

print(resultado)

#METODO DE CADENAS

cadena1 = "hola wachin"
cadena2 =  "buen dia"
cadena3 = "123455656"
#dir es una funcion de python que muestra el valor en pantalla
#  print(dir(cadena1))

resultado = dir(cadena1)
print(resultado)

#upper convierte  el dato en mayuscula pero va luego del dato
# dato.upper()

mayuscula = cadena1.upper()
print(mayuscula)

#lower es lo mismo que upper solo que cambia la oracion a minuscula
# dato.lower()

minuscula = cadena2.lower()
print(minuscula)

#capitalize convierte la 1era letra en mayuscula
# dato.capitalize()

primer_letra_mayus = cadena2.capitalize()
print(primer_letra_mayus)

#otro tipo de metodo
#metodo find es buscar un valor que le pidamos / devuelve -1 si no encuentra nada

busqueda_find = cadena1.find("hola")
print(busqueda_find)

#busqueda una cadena en otra cadena / si no encuentra nada tira una excepcion
busqueda_index = cadena1.index("w")
print(busqueda_index)

#metodo de consulta numerico o alfa numerico
#isnumeric -> saber si es Nº o no si es tira True y si no tira False

es_numerico = cadena3.isnumeric()
print(es_numerico)

#isalpha cuenta solo caracteres desde la A a la Z

es_alfaNumeico = cadena1.isalpha()
print(es_alfaNumeico)

#count busca una cadena en otra cadena. Cuenta lo que pidas que busque

contar_coincidencia = cadena1.count(a)
print(contar_coincidencia)

#len es una FUNCION de cantidad de caracteres que tiene una cadena

contar_carcteres = len(cadena1)
print(contar_carcteres)
#################################

#ANOTAR LOS ULT 4 METODOS DESDE EL MIN 2:05:36

##################################

#METODO DE LISTAS

#Metodo 1º: list = crea una lista

lista = list(["hola" , "lauta" , "iaro" , "barto" , 78 , 56 , True])

#Metodo 2º: len = cuenta cant de elementos de la lista

resultado = len(lista)
print(resultado)

#Metodo 3º: append = agrega un elemento a la lista

lista.append("lalo")
print(lista)

#Metodo 4º: insert = agrega un elemento a la lista en el indice especificado

lista.insert(2 ,"jaja" )
print(lista)

#Metodo 5º: extend = agrega varios elementos a la lista

lista.extend([False , 2030])
print(lista)

#Metodo 6º:  pop = elimina un elemento de una lista, pide indice y devulve valor

lista.pop(0) #si ponen un -1 dentro del metodo elimina el ultimo elemento de la lista
print(lista) #y si ponen un -2 3 4 y asi sucesivamente 

#Metodo 7º: remove = remueve un elemento de una lista, pide valor

lista.remove("barto")
print(lista)

#Metodo 8º: clear = elimina todos los elementos de una lista

#lista.clear()
#print(lista)

#Metodo 9º: sort = ordena una lista de dorma ascendente a descendente

#lista.sort()
#print(lista)

#Metodo 10º: reverse = invierte los elementos de una lista

lista.reverse()
print(lista)

#-------------------------------------------------
#METODO DE DICCIONARIO min 2:30:16
#-------------------------------------------------

#ENTRADA DE DATOS min

#input = pedir dato, info al usuario.  Devuelve texto

nombre = input("escribi tu nombre: ")
print("su nombre es" + nombre)

#pedir un numero
#convierto el num a entero 
numero = input("dame un numero: ")
resultado = int(numero) * 2
print(resultado)

#trabajar con numeros con coma

numero2 = input ("dame un numero")
resultado2 = float(numero2) * 2
print(resultado2)
#----------------------------
#EJERCICIO PRACTICO 1 hacerlo
#----------------------------
#Variable 2.0


#---------------------
#diccionario 2.0


#-------------------------------------------
#BUCLEs

#FOR = elemento iterable, algo que defina y como se repita el codigo
#listas - tuplas 

animales = ["perro" , "gato" , "loro" , "cocodrilo"]
numeros = [19 , 34 , 233 , 45]
for animal in animales:

    print("el animal es: "  + animal)
    # de esta forma muestra todos los elementos de la lista

for numero in numeros:
    resultado0 = numero * 10
    print(resultado0)

#dos iteraciones en dos listas o mas: debe tener la misma cantidad de elementos

for numero , animal in zip(animales , numeros):
    print(f"reccorriendo lista 1: {numero}")
    print(f"recorriendo lista 2: {animal}")

for num in range(10 , 20):
    print(num)
    
#la forma de recorrer lista como abajo no es "correcta"
    
for num in range(len(numeros)):
    print(numeros[num])

#FORMA CORRECTA
    
#for num in enumerate(numeros): #muestra el indice y valor
  #      print[num]
        # no se que tiene

for num in enumerate(numeros): # muestra el indice de la lista
        print(num[0])
        
for num in enumerate(numeros): # muestra el valor de la lista
        print(num[1])  

for num in enumerate(numeros): # muestra los dos 
        indice = num[0]
        valor=num[1]
        print(f"el indice es: {indice} y el valor de la lista es: {valor}")

#usando el else
for numero in numeros:
    
    print(f"ejecutando el ultimo bucle, valor actual: {numero}")
else:
    print("el bucle termina")

# se puede hacer lo mismo con tuplas;  min 3:49:07 recorrer diccionarios

#evitando que coma una granada con la funcion continue

frutas = ["manzana" , "banana" , "pera" , "durazno" , "granada" , "ciruela"]
cadena = "Hola Lautaro"
numeros = [2 , 4 , 8 , 10]
for fruta in frutas:
    if fruta == "granada":
        continue
    print(f"voy a comer una {fruta}")

#evitar que el bulce siga ejecutandose
    
for fruta in frutas:
    if fruta == "pera":
        break
    print(f"voy a comer una {fruta}")
else:
    print("termino")
    
#recorrer  cadena de texto

for letra in cadena:
    print(letra)

#for en una sola linea de codigo
numeros_duplicados = [x*2 for x in numeros]
print(numeros_duplicados)
#----------------------------
#COMO USAR WHILE = es otro bucle que funciona con True
#----------------------------
# mientras que la condicion se cumpla se va a seguir ejecutando
contador = 0 

while contador < 10:
    print(contador)
    contador += 1
print("el while llego a su fin")
#-----------------------------
#FUNCIONES INTEGRADAS
#-----------------------------

#--------------------
#FUNCIONES PROPIAS
#---------------------
#funcion simple
def saludar():
    print("hola master como estas? ")
#ejecutando la funcion simple
saludar()
#agregar un parametro
def saludar(nombre , sexo):
    sexo = sexo.lower()
    if(sexo == "mujer"):
        adjetivo = "reina"
    elif(sexo == "hombre"):
        adjetivo = "titan"
    else:
        adjetivo = "crack"
    print(f"hola {nombre}, como estas {adjetivo}? ")
saludar("lauta" , "Hombre")
saludar("juana" , "mujer")
saludar("juan" , "no binario")

#Crear una funcion que retorne valores, para no mostrar en la pantalla del usuario

def crear_contraseña_random(num):
    chars= "abcdefghij"
    num_entero = str(num)
    num = int(num_entero[0])
    num * 2
    c1 = num - 2
    c2 = num - 8
    c3 = num - 5
    contraseña = f"{chars [c1]}{chars [c2]}{chars [c3]}{num_entero*2}"
    return contraseña
    #print(contraseña) # el return nos guarda valores
password = crear_contraseña_random(45)
frase = (f"su nueva contraseña es {password}")
print(frase)

#parametro con numeros

#forma no optima : 
#def suma(lista):
#    numeros_sumados = 0
 #   for numero in lista:
  #      numeros_sumados = numeros_sumados + numero
    #return numeros_sumados
#resultado = suma([5,3,9,56,2])
#print(resultado)

#forma "optima " de sumar con el parametro args y se debe usar al final del definir
#la funcion sum funciona para lista y tuplas y hace que se sumen
def suma(nombre, *numeros):
    return f"{nombre}, la suma de tus numeros es: {sum(numeros)}"

resultado = suma("lauta", 3,5,9,2)
print(resultado)

#seguir viendo el video en otro momento, ya es todo hasta aca de lo que vimos en clase 
