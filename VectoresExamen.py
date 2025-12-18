                #EJERCICIO 1 AUXILIATURA
#Dado un vector a(n), ordenar en forma descendente los valores fibo
def vector_fibo(n):
    fibov= []
    a=-1
    b=1
    fibo=0
    for i in range (n):
        fibo=a+b
        fibov.append(fibo)
        a=b
        b=fibo
    return fibov
def ordenar_desc_fibo(numeros):
    fv=vector_fibo(20)
    for i in range (len(numeros)):
        if(numeros[i]in fv):
            aux=0
            for j in range(len(numeros)):
                if(numeros[j] in fv):
                    if(numeros[j]<numeros[i]):
                        aux=numeros[i]
                        numeros[i]=numeros[j]
                        numeros[j]=aux
    return numeros

#numeros=[5,9,8,5,2,3,6,7]
#print(numeros)
#ordenar_desc_fibo(numeros)
#print(numeros)


                #EJERCICIO 2 AUXILIATURA
#Dado un vector a(n), invertir sus elementos en el mismo vector en rangos de k en k.
def invertir_elementos_k_en_k(numeros,k):
    pos1 = 0
    pos2 = k - 1
    for i in range(len(numeros)):
        if(pos2<len(numeros)):
            aux=0
            aux=numeros[pos2]
            numeros[pos2]=numeros[pos1]
            numeros[pos1]=aux
            pos1=pos2+1
            pos2=pos2+k

numeros=[1,9,7,5,2,8,6,3]
#print(numeros)
#invertir_elementos_k_en_k(numeros,4)
#print(numeros)


                #EJERCICIO 3 AUXILIATURA
#Dado un vector a(n), ordenar de forma ascedente los valores impares y descendentes los valores pares en el mismo vector
def ordenar_ascente_impares(numeros):
    for i in range(len(numeros)):
        if(numeros[i]%2!=0):
            for j in range(len(numeros)):
                if(numeros[j]%2!=0):
                    if(numeros[i]<numeros[j]):
                        aux=numeros[i]
                        numeros[i]=numeros[j]
                        numeros[j]=aux
    return numeros


def ordenar_descente_pares(numeros):
    for i in range(len(numeros)):
        if(numeros[i]%2==0):
            for j in range(len(numeros)):
                if(numeros[j]%2==0):
                    if(numeros[i]>numeros[j]):
                        aux=numeros[i]
                        numeros[i]=numeros[j]
                        numeros[j]=aux
    return numeros

#MAIN
#numeros=[5,9,8,5,2,3,6,7]
#print(numeros)
#ordenar_descente_pares(numeros)
#ordenar_ascente_impares(numeros)
#print(numeros)


                #EJERCICIO 4 AUXILIATURA
#Dado un vector a(n), ordenar  cada K elementos en forma ascendente y P descendente, asi sucesivamente

def ordenar_asc_des(num,k,p):
    puntero1=0
    puntero2=k

    while(puntero1<len(num)):

        puntero2=min(len(num),puntero2)
        for i in range (puntero1,puntero2):
            for j in range (puntero1,puntero2):
                if(num[i]<num[j]):
                    aux=num[i]
                    num[i]=num[j]
                    num[j]=aux

        puntero1=puntero2
        puntero2=puntero1+p
        puntero2 = min(len(num), puntero2)
        for m in range(puntero1,puntero2):
            for n in range(puntero1,puntero2):
                if(num[m]>num[n]):
                    aux=num[m]
                    num[m]=num[n]
                    num[n]=aux
        puntero1=puntero2
        puntero2=puntero2+k


#numeros= [1,9,7,5,2,8,6,3,7,9,5,6]
#print(numeros)
#ordenar_asc_des(numeros,5,5)
#print(numeros)


                #EJERCICIO 5 AUXILIATURA
#Dado un vector a(n), eliminar los valores que se repiten
def eliminar_repetidos(numeros):
    cont=0
    numeros_n = []
    for i in numeros:
        if i not in numeros_n:
            numeros_n.append(i)
        else:
            cont += 1
    while(cont!=0):
        numeros_n.append(0)
        cont-=1
    return  numeros_n



#numeros=[6,9,8,5,2,3,6,7,1,8,9,4]
#print(numeros)
#numeros=eliminar_repetidos(numeros)
#print(numeros)











