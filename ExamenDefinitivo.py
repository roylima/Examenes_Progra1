                #Examen
#Ejercicio 1
def serie_montaña(n):
    cont=0
    if(n>0):
        print(0)
        cont+=1



#EJERCICIO 2
def unir_rango(k,cad1,cad2):
    cadFinal=""
    total=len(cad1)+len(cad2)
    i1=0
    i2=k
    j1=0
    j2=k
    while total>len(cadFinal):
        for l in range(i1,i2):
            cadFinal=cadFinal+cad1[l]
        i1=i2
        i2=min(len(cad1),k+i2)
        for m in range(j1, j2):
            cadFinal = cadFinal + cad2[m]
        j1 = j2
        j2 = min(len(cad2), k+j2)

    return cadFinal
#estcamamoinas mnteuri
#cad1="estamos muriendo de hambre"
#cad2="caminante no hay camino"
#k=int(input("Ingrese rango: "))
#cad1=input("Ingrese cadena1: ")
#cad2=input("Ingrese cadena2: ")
#cadFin=unir_rango(k,cad1,cad2)
#print(cadFin)



#EJERCICIO2
def generar_matriz(n):
    matriz=[]
    for i in range(n):
        matriz.append([0]*n)
    return matriz
def imprimir_matriz(matriz):
    for i in matriz:
        print(i)

def matriz_diamante(n):
    matriz=[]
    largo=n//2
    v_max=largo+1
    for i in range(n):
        lista=[]
        for j in range(n):
            distancia=abs(i-largo)+abs(j-largo)
            valor=v_max-distancia
            if(valor<0):
                valor=0
            lista.append(valor)
        matriz.append(lista)
    return matriz
matriz=matriz_diamante(5)
imprimir_matriz(matriz)
