A = [
    [1, 2, 3],
    [4, 5, 6]
]

B = [
    [7, 8],
    [9, 10],
    [11, 12]
]

filas_A = len(A)
columnas_A = len(A[0])
filas_B = len(B)
columnas_B = len(B[0])

if columnas_A != filas_B:
    print("Las matrices no se pueden multiplicar")
else:
    resultado = []
    i = 0
    while i < filas_A:
        fila = []
        j = 0
        while j < columnas_B:
            fila.append(0)
            j += 1
        resultado.append(fila)
        i += 1

    i = 0
    while i < filas_A:
        j = 0
        while j < columnas_B:
            k = 0
            while k < columnas_A:
                resultado[i][j] += A[i][k] * B[k][j]
                k += 1
            j += 1
        i += 1

    i = 0
    while i < filas_A:
        print(resultado[i])
        i += 1
