#================================================

        #EJERCICIO 1 EXAMEN DE AUXILIATURA
#nuestras vidas se definen por las oportunidades incluso las que perdemos

#a) mostrar aquellas palabras con mas consonantes consecutivas

def cantidad_de_consonates_consecutivas(cad):
    num=0
    con=0
    for l in cad:

        if(l!="A" and l!="E" and l!="I" and l!="O" and l!="U" ):
            num=num+1
            if (num>con):
                con=num
        else:
            num=0
    return con

def palabras_consonantes_consecutivas(parr):
    parr=parr.upper()
    palabras=parr.split()
    max= 0
    for i in palabras:
        num = cantidad_de_consonates_consecutivas(i)
        if(num>max):
            max=num
    for i in palabras:
        num = cantidad_de_consonates_consecutivas(i)
        if(num==max):
            print(i)

#b) mostrar aquellas palabras con mas vocales
def cantidad_de_vocales(cad):
    num=0

    for l in cad:
        if(l=="A" or l=="E" or l=="I" or l=="O" or l=="U" ):
            num+=1
    return num

def palabras_con_mas_vocales(parr):
    parr=parr.upper()
    palabras=parr.split()
    max= 0
    for i in palabras:
        num = cantidad_de_vocales(i)
        if(num>max):
            max=num
    for i in palabras:
        num = cantidad_de_vocales(i)
        if(num==max):
            print(i)

#MAIN
#parr=input("Ingrese Frase: ")
#palabras_consonantes_consecutivas(parr)
#palabras_con_mas_vocales(parr)

        #EJERCICIO 2 EXAMEN DE AUXILIATURA
# Dada uba cadena cad, repetir esta cadena hasta encontrar un tamaño de k>longitud cad

def repetir_cadena(cad, k):
    num = 0
    resultado = ""
    while num < k:
        for i in cad:
            if num < k:
                resultado += i
                num += 1
            else:
                break  # Si llegamos al límite, salimos del for

    return resultado

#MAIN
#texto_final = repetir_cadena("uvita", 12)
#print(texto_final)


            # EJERCICIO 3 EXAMEN DE AUXILIATURA
#Verificar si dos frases tienen la misma cantidad de consonantes
#tenerte fue una foto tuya en mi cartera
#no aprendes a querer la espina
def cantidad_de_consonates(cad):
    num=0

    for i in cad:
        if (i != " "):
            if (i not in "aeiouAEIOUáéíóú"):
                num += 1

    return num
def verificar_cantidad(cad1,cad2):
    cnt1=cantidad_de_consonates(cad1)
    cnt2=cantidad_de_consonates(cad2)
    if(cnt1 == cnt2):
        print('si')
    else:
        print('no')

#MAIN
#cadena = input("Ingrese frase 1: ")
#cadena2 = input("Ingrese frase 2: ")
#verificar_cantidad(cadena,cadena2)

            # EJERCICIO 4 EXAMEN DE AUXILIATURA
#Cambiar la paabra mas corta por la mas larga
def cambiar_palabras_corta_por_larga(parr):
    palabras= parr.split()
    cad_larga=""
    cad_corta=""
    max=0
    min=100000
    for pal in palabras:
        if(len(pal) > max):
            cad_larga=pal
            max=len(pal)
        if(len(pal)<min):
            cad_corta=pal
            min=len(pal)

    for i in range (len(palabras)):
        if(palabras[i]==cad_larga):
            palabras[i]=cad_corta

        elif(palabras[i]==cad_corta):
            palabras[i]=cad_larga

    return " ".join(palabras)
#MAIN
#parrafo=input("Ingrese frase: ")
#parrafo=cambiar_palabras_corta_por_larga(parrafo)
#print(parrafo)

            # EJERCICIO 5 EXAMEN DE AUXILIATURA
#Dada una frase: esa herramienta que esta alli es semiautomatica ,se pide:
#A) Mostrar todas las palabras qeu contienen la palabra "w" que sera introducida por reclado
#b) Mostrar todas aquellas palabras que tienen vocales consecutivas
#c) Eliminar aquellas palabras que tiene al menos dos caracteres iguales

def verificar_contiene(cad,w):
    # En Python, el operador 'in' busca la subcadena completa
    if w in cad:
        return True
    else:
        return False



def mostrar_contiene_w(cad,w):
    palabras = cad.split()
    for pal in palabras:
        if(verificar_contiene(pal,w)):
            print(pal, end=" ")

#b)
def cantidad_vocales_consecutivas(pal):
    num=0
    cont=0
    for l in pal:
        if(l in "aeiouáéíóú"):
            num += 1
            if(num>cont):
                cont=num
        else:
            num=0
    return cont

def palabras_vocales_consecutivas(frase):
    palabras=frase.split()
    for pal in palabras:
        x= cantidad_vocales_consecutivas(pal)
        if(x>=2):
            print(pal, end=" ")

#c)
def letras_repetidas(pal):
    sw=False
    for l in pal:
        rep= l*2
        if rep in pal:
            return True
    return sw

def eliminar_palabras_caracteres_iguales(parr):
    nuevo= []
    palabras=parr.split()
    for pal in palabras:
        if not letras_repetidas(pal):
            nuevo.append(pal)
    return  " ".join(nuevo)

frase=input("Ingrese la frase: ")
w=input("ingrese w: ")
mostrar_contiene_w(frase,w)
print()
palabras_vocales_consecutivas(frase)
print()
nueva_frase=eliminar_palabras_caracteres_iguales(frase)
print(nueva_frase)
