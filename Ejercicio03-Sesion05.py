n = int(input("Ingrese el número de filas: "))
m = int(input("Ingrese el número de columnas: "))

matriz = []
i = 0
while i < n:
    fila = []
    j = 0
    while j < m:
        valor = int(input("Ingrese un valor: "))
        fila.append(valor)
        j += 1
    matriz.append(fila)
    i += 1

j = 0
while j < m:
    suma = 0
    i = 0
    while i < n:
        suma = suma + matriz[i][j]
        i += 1

    if suma > 50:
        print("La columna", j + 1, "se excedio la cantidad")

    j += 1
print("Matriz:")
i = 0
while i < n:
    print(matriz[i])
    i += 1
