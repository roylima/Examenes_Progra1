def rotar_k_veces_izq(bin_x, k):
    largo = len(bin_x)
    k = k % largo
    return bin_x[k:] +bin_x[:k]


x = int(input("Ingrese x entero: "))
k = int(input("Ingrese k (veces a rotar): "))

bin_x = format(x, "08b")
print(f"Original: {bin_x}")
print(f"Original: {int(bin_x,2)}")

resultado = rotar_k_veces_izq(bin_x, k)
print(f"Rotado  : {resultado}")
print(f"Rotado  : {int(resultado,2)}")