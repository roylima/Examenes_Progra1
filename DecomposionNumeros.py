# n  =120
#1 ,2, 0

#===================
    #FORMULAS , n=numero que queremos decomponer
        #CANTIDA DE DIGITOS : cd = int(math.log10(n)) + 1
        #DECOMPONER DERECHA: dig = n%10
            #ACTUALIZAR: n = n//10
        #DECOMPONER IZQUIERDA : dig = n div 10**(cd-1)
            #ACTUALIZAR: n=n%10**(cd-1)

#===================
import math


def contar_digitos_con_log(n):
    #ANTES SE DEBE VERIFICAR QUE NO SEA 0 NI NEGATIVO
    cd = int(math.log10(n)) + 1
    return cd


def descomponer_como_cadena(n_str):
    for digito in n_str:
        # Imprime cada dígito seguido de un espacio, sin saltos de línea
        print(digito, end=" ")
    print()

def despomponer_como_numero_Por_Derecha(h):

    while(h!=0):
        dig=0
        dig=h%10
        print(dig, end=' ')
        h=h//10 #importante la division enterea
                #en caso de java al ser "int h " nos sirve h=h/10 , ya tomara la parte entera
    print()

def descomponer_como_numero_Por_Izquierda(m):
    while(m!=0):
        cd = contar_digitos_con_log(m)
        dig= int(m / 10**(cd-1))
        print(dig, end=' ')
        m=m%10**(cd-1)


#main
#OJJOOOO que se debe aumentar condicionales de que, si un numero es negativo o 0??

print('numero original : 18022')
descomponer_como_cadena("18022")
print('numero original Derecha : 12')
despomponer_como_numero_Por_Derecha(12)
print('numero original Izquierda : 12')
descomponer_como_numero_Por_Izquierda(12)