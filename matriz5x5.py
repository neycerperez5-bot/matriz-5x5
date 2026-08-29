FILAS = 5
COLUMNAS = 5

matriz = [[0 for _ in range(COLUMNAS)] for _ in range(FILAS)]

print("INGRESO DE DATOS EN LA MATRIZ 5x5")
print("Escriba un número entero para cada posición.\n")

for fila in range(FILAS):
    for columna in range(COLUMNAS):
        while True:
            try:
                valor = int(
                    input(
                        f"Ingrese el valor para la posición "
                        f"[{fila}][{columna}]: "
                    )
                )
                matriz[fila][columna] = valor
                break
            except ValueError:
                print("Entrada no válida. Debe escribir un número entero.")

print("\nMATRIZ INGRESADA")
print("+" + "---------+" * COLUMNAS)

for fila in matriz:
    print("|", end="")
    for valor in fila:
        print(f"{valor:^9}|", end="")
    print()
    print("+" + "---------+" * COLUMNAS)

