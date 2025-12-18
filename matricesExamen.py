def generara_matriz_n(n):
    matriz=[]
    cont=0
    for i in range(n):
        fila = []
        for j in range(n):
            cont+=1
            fila.append(cont)
        matriz.append(fila)

    return matriz

def generar_matriz_n_Version2(n):
    matriz = []
    for i in range(n):
        matriz.append([0] * n)
    return matriz

def imprimir_matriz(m):
    for i in range(len(m)):
        print(m[i])

def impar_0(matriz):
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if(matriz[i][j]%2!=0):
                matriz[i][j]=0
    return matriz

                    #EJERCICIO 1 AUXILIATURA
#MATRIZ CARACOL (4 FORS EN UN WHILE N*N)
def generar_matriz_caracol(n):

    matriz = []
    for i in range(n):
        matriz.append([0] * n)

    # 2. Definir los límites (paredes)
    inicio_fil = 0
    fin_fil = n - 1
    inicio_col = 0
    fin_col = n - 1

    num = 1  # El contador que vamos a escribir

    while num <= n * n:

        # A) Llenar fila superior (de Izquierda a Derecha) ->
        for j in range(inicio_col, fin_col + 1):
            matriz[inicio_fil][j] = num
            num += 1
        inicio_fil += 1  # Bajamos el techo porque ya se llenó

        # B) Llenar columna derecha (de Arriba a Abajo) v
        for i in range(inicio_fil, fin_fil + 1):
            matriz[i][fin_col] = num
            num += 1
        fin_col -= 1  # Movemos la pared derecha hacia adentro

        # C) Llenar fila inferior (de Derecha a Izquierda) <-
        if inicio_fil <= fin_fil:  # Verificamos que aun queden filas
            for j in range(fin_col, inicio_col - 1, -1):
                matriz[fin_fil][j] = num
                num += 1
            fin_fil -= 1  # Subimos el piso

        # D) Llenar columna izquierda (de Abajo a Arriba) ^
        if inicio_col <= fin_col:
            for i in range(fin_fil, inicio_fil - 1, -1):
                matriz[i][inicio_col] = num
                num += 1
            inicio_col += 1  # Movemos la pared izquierda hacia adentro

    return matriz

#n=int(input("Ingrese n:  "))
#matriz= generar_matriz_caracol(n)
#imprimir_matriz(matriz)



                    #EJERCICIO 2 AUXILIATURA
#MATRIZ ZIG ZAG
def generar_matriz_zigzag(n):

    matriz=generar_matriz_n_Version2(n)
    valor = 1
    fila=0
    columna=0
    direccion_arriba = True  # True = diagonal arriba, False = diagonal abajo

    while valor <= n * n:
        matriz[fila][columna] = valor
        valor += 1

        if direccion_arriba:
            # Movimiento en diagonal hacia arriba
            if columna == n - 1:
                # Llegamos al borde derecho, bajar una fila
                fila += 1
                direccion_arriba = False
            elif fila == 0:
                # Llegamos al borde superior, mover a la derecha
                columna += 1
                direccion_arriba = False
            else:
                # Movimiento normal diagonal arriba
                fila -= 1
                columna += 1
        else:
            # Movimiento en diagonal hacia abajo
            if fila == n - 1:
                # Llegamos al borde inferior, mover a la derecha
                columna += 1
                direccion_arriba = True
            elif columna == 0:
                # Llegamos al borde izquierdo, bajar una fila
                fila += 1
                direccion_arriba = True
            else:
                # Movimiento normal diagonal abajo
                fila += 1
                columna -= 1

    return matriz

def zig_zag(n):
    matriz=generar_matriz_n_Version2(n)
    columna=0
    fila=0
    Direccion=True
    valor=1
    while valor<=n*n:
        matriz[fila][columna]=valor
        valor+=1
        if Direccion:
            if(columna==n-1):
                fila+=1
                Direccion=False
            elif(fila==0):
                columna+=1
                Direccion=False
            else:
                fila-=1
                columna+=1
        else:
            if (fila == n - 1):
                columna += 1
                Direccion = True
            elif (columna == 0):
                fila += 1
                Direccion = True
            else:
                fila += 1
                columna -= 1
    return matriz

#matriz=zig_zag(4)
#imprimir_matriz(matriz)




                #EJERCICIO 3 AUXILIATURA
#Sucecion Cantor
def genera_matriz_Cantor(n):
    matriz=[]

    for i in range(1,n+1):
        fila = []
        for j in range(1,n+1):
            fila.append(f"{i}/{j}")
        matriz.append(fila)

    return matriz

def serie_cantor_zig_zag(n):
    serie=[]
    matriz=genera_matriz_Cantor(n)
    direccion=True
    columna=0
    fila=0
    valor=1
    while (valor<=n*n):
        serie.append(matriz[fila][columna])
        valor+=1
        if direccion:
            if(columna==n-1):
                fila+=1
                direccion=False
            elif(fila==0):
                columna+=1
                direccion=False
            else:
                fila-=1
                columna+=1
        else:
            if (fila == n - 1):
                columna += 1
                direccion = True
            elif (columna == 0):
                fila += 1
                direccion = True
            else:
                fila += 1
                columna -= 1
    return serie

#serie=serie_cantor_zig_zag(5)
#k=int(input("Ingrese que termino de la serie quiere ver: "))
#k=k-1
#print(serie[k])


                #EJERCICIO 4 AUXILIATURA
#Matriz Cruz
def generar_matriz_diamante(n):

    matriz = []
    centro = n // 2  # En n=5, el centro es 2
    valor_max = centro + 1  # En n=5, el valor máximo es 3 (ver imagen)

    for i in range(n):
        fila = []
        for j in range(n):
            # Calculamos la distancia de la casilla actual al centro
            distancia = abs(i - centro) + abs(j - centro)

            # Restamos la distancia al valor máximo
            valor = valor_max - distancia

            # Si el resultado es negativo, ponemos 0
            if valor < 0:
                valor = 0

            fila.append(valor)
        matriz.append(fila)

    return matriz


def matriz_diamante(n):
    matriz=[]
    centro=n//2
    v_max=centro+1
    for i in range (n):
        lista=[]
        for j in range(n):
            distancia=abs(i-centro)+abs(j-centro)
            valor=v_max-distancia
            if(valor<0):
                valor=0
            lista.append(valor)
        matriz.append(lista)
    return matriz

def zig_zag_matriz_diamante(matriz):
    n=len(matriz)
    direccion=True
    columna =0
    fila=0
    valor=1
    while (valor <= n*n):
        print(matriz[fila][columna], end=" ")
        valor+=1
        if(direccion):
            if(columna==n-1):
                fila+=1
                direccion=False
            elif(fila==0):
                columna+=1
                direccion=False
            else:
                fila-=1
                columna+=1
        else:
            if (fila == n - 1):
                columna += 1
                direccion = True
            elif (columna == 0):
                fila += 1
                direccion = True
            else:
                fila += 1
                columna -= 1

matriz= matriz_diamante(5)
imprimir_matriz(matriz)
zig_zag_matriz_diamante(matriz)