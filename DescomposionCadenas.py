#===================
    #FORMULAS , n=numero que queremos decomponer
        #CANTIDA DE letas mas espacios: len(cad)

#===================
# forma 1:
def descomponer_cadena_con_in(cad1):

    for letra in cad1:
        print(letra, end=" ")
    print()

#forma 2:
def descomponer_cadena_con_in_range(cad):

    for indice in range(len(cad)):
        print(cad[indice],end=" ") # Imprime la letra en esa posición/índice

def camello(cad):
    cad=cad.lower()
    sw=0
    for l in cad:
        if(l!= " "):
            if (sw == 0):
                l = l.lower()
                sw = 1
            else:
                l = l.upper()
                sw = 0
            print(l, end="")
        else:
            print(l,end="")

def camello_Vocales(cad):
    sw=0
    cad=cad.lower()
    for l in cad:
        if(l!=" "):
            if(l=='a' or l=='e' or l=='i' or l=='o'or l=='u'):
                l=l.upper()
                print(l, end="")
            else:
                print(l,end="")
        else:
            print(l,end="")

def camello_Consonantes(cad):
    cad=cad.lower()
    for l in cad:
        if(l!=" "):
            if(not(l=='a' or l=='e' or l=='i' or l=='o'or l=='u')):
                l=l.upper()
                print(l, end="")
            else:
                print(l,end="")
        else:
            print(l,end="")

def camello_Consonantes2(cad):
    cad=cad.lower()
    for l in cad:
        if(l!=" "):
            if(l!="a" and l!="e"and l!="i"and l!="o"and l!="u"):
                l=l.upper()
                print(l, end="")
            else:
                print(l,end="")
        else:
            print(l,end="")

#la importanciaaaaaa del .split
def separar_palabras_de_parrafos(parr):
    palabras=parr.split()
    for i in palabras:
        print (i)
separar_palabras_de_parrafos("HOLA MUNDDOOOO QUE HACE   LOCOO")



