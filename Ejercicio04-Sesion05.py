n = int(input("Ingrese la dimensión de la matriz identidad: "))

matriz = []

i = 0
while i < n:
    fila = []
    j = 0
    while j < n:
        if i == j:
            fila.append(1)
        else:
            fila.append(0)
        j += 1
    matriz.append(fila)
    i += 1

print("Matriz identidad:")
i = 0
while i < n:
    print(matriz[i])
    i += 1
