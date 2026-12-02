def  buscador_de_vocales(palabra,vocal):
    a=0
    e=0
    i=0
    o=0
    u=0
    for x in range(len(palabra)):
        for y in range(len(vocal)):
            if palabra[x]==vocal[y]:
                if palabra[x]=="a":
                    a=a+1
                elif palabra[x]=="e":
                    e=e+1
                elif palabra[x]=="i":
                    i=i+1
                elif palabra[x]=="o":
                    o=o+1
                elif palabra[x]=="u":
                    u=u+1
                elif palabra[x]==" ":
                    a=e=i=o=u=0
    return a,e,i,o,u

def buscador_caracteres_invalidos(palabra):
    while True:
        errores=[" ","[ ¡ E R R O R ! ]"," ","[ ! ] Para que tu palabra sea valida:","1) NO debe ser una oración (Hola Mundo!)","2) NO debe tener números (1,2,3)","3) NO debe tener símbolos (+,-,=)", "4) NO debe tener espacios (_)"," "]
        palabra=input("Ingrese una palabra: ").lower()
        if palabra.isalpha():
            return palabra
        else:
            for error in errores:
                print(error)

def terminar_busqueda():
    verificacion=input("Desea seguir ingresando palabras?: ").lower()
    return verificacion

def salir():
    input("Presione ENTER para finalizar")
    exit()

palabra=''
cantidades=["La cantidad de A es:","La cantidad de E es:","La cantidad de I es:","La cantidad de O es:","La cantidad de U es:"]
opciones=["Opciones:","1) No", "2) ENTER para ingresar otra palabra"]
vocal=["a","e","i","o","u"]
tipo_de_palabra=type(palabra)
    
while True:

        palabra=buscador_caracteres_invalidos(palabra)
        longitud=len(palabra)

        resultado=buscador_de_vocales(palabra,vocal)
        
        print("La cantidad de carácteres de la palabra [", palabra, "] es:", longitud)

        for i in range(len(cantidades)):                    # range(len(cantidades)): Genera una secuencia de números
            print(cantidades[i], resultado[i])              # desde 0 hasta 4 (porque len(cantidades) es 5)
                                                                                     # el bucle trabajará con i = 0, 1, 2, 3, 4
        for opcion in opciones:                                 # cantidades[i]: Accede a cada elemento de la lista cantidades usando su índice i
            print(opcion)                                                 # Esto significa que en cada repetición del bucle, tomará la frase de cada vocal                                                                                                                                                                      
                                                                                     # resultado[i]: es la variable que almacena el conteo de cada vocal en la palabra ingresada.
        verificacion=terminar_busqueda()             # obtiene el conteo de cada vocal según el índice i
        if verificacion=="no":
            salir()   
    


    

        
    
    
        

        
        
    
    
    
    
