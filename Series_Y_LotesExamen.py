        #EJERCICIO 1 AUXILIATURA
#Monataña Rusa
#n=10
#x=10
#10 11 10 11 12 11 10 11 12 13

def generar_montaña_rusa(n,x):
    lim=x+1
    cnt=0
    if(x>0):
        print(x, end=" ")
        cnt+=1
    while cnt<n:
        #subida
        num=x+1
        while num<=lim and cnt<n:
            print(num, end=" ")
            num+=1
            cnt+=1

        #bajada
        num=lim-1
        while num>=x and cnt<n:
            print(num, end=" ")
            num-=1
            cnt+=1

        lim+=1

#MAIN
#generar_montaña_rusa(10,10)


        #EJERCICIO 2 AUXILIATURA
#Dado un lote de n numeros, contar cuantos se encuentran depúes de un numero impar
def cantidad_despues_impares(n):
    num=[None]*(n+1)
    cnt=0
    for i in range (n):
        x=int(input("Ingrese numero:"))
        num[i]=x
    for i in range (len(num)-1):
        numero=num[i]
        print(numero, end=" ")
        if(numero%2!=0 and num[i+1]!=None):
            cnt+=1
    print(f"\n\nCantidad: {cnt}")

#MAIN
#cantidad_despues_impares(7)


        #EJERCICIO 2 AUXILIATURA
#Dado un numero de 4 digitos eliminar el digito mayor
import math
def cantidad_de_digitos(num):
    cnt=int(math.log10(num))+1
    return cnt

def eliminar_numero_mayor():
    num=int(input("Ingrese numero de 4 digitos: "))
    cnt=cantidad_de_digitos(num)
    while(cnt!=4):
        num = int(input("Ingrese numero de 4 digitos: "))
        cnt = cantidad_de_digitos(num)
    may=0
    ori=num
    for i in range(cnt):
        x=num%10
        if(x>may):
            may=x
        num=num//10

    num=str(ori)
    cadena_num=""
    for i in num:
        if (int(i)!=may):
            cadena_num=cadena_num+str(i)

    return int(cadena_num)

#numero=eliminar_numero_mayor()
#print(numero)


        # EJERCICIO 3 AUXILIATURA
#Dado un lote de n numeros , promediar los pares y los impares
def promediar_pares_impares():
    n=int(input("ingrese n: "))
    while(n<=0):
        n = int(input("ingrese n: "))

    numeros=[]
    for i in range (n):
        num=int(input("Ingrese numero: "))
        numeros.append(num)
    for i in numeros:
        print(i,end=" ")
    print()

    cnt_p=0
    cnt_i=0
    sum_p = 0
    sum_i = 0
    for i in numeros:
        if(i%2==0):
            cnt_p+=1
            sum_p=sum_p+i
        else:
            cnt_i+=1
            sum_i=sum_i+i
    print(f'Promedio pares: ',sum_p/cnt_p)
    print(f'Promedio impares: ', sum_i/cnt_i)

promediar_pares_impares()

