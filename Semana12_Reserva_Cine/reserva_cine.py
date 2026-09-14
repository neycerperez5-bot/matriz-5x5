"""Reserva de un asiento en una sala de cine de 3 filas por 4 columnas."""

# Se crea la matriz con 3 filas y 4 columnas. El 0 representa un asiento libre.
asientos = [[0 for columna in range(4)] for fila in range(3)]


def solicitar_indice(mensaje, minimo, maximo):
    """Solicita un número entero dentro del intervalo indicado."""
    while True:
        try:
            indice = int(input(mensaje))
            if minimo <= indice <= maximo:
                return indice
            print(f"Dato fuera de rango. Ingrese un número entre {minimo} y {maximo}.")
        except ValueError:
            print("Entrada no válida. Debe ingresar un número entero.")


# Se solicita la ubicación del asiento que el usuario desea reservar.
fila = solicitar_indice("Ingrese la fila (0 a 2): ", 0, 2)
columna = solicitar_indice("Ingrese la columna (0 a 3): ", 0, 3)

# El 1 representa que el asiento ha sido reservado.
asientos[fila][columna] = 1

# Se muestra la sala completa mediante dos bucles anidados.
print("\nEstado de la sala:")
for fila_asientos in asientos:
    for estado_asiento in fila_asientos:
        print(estado_asiento, end=" ")
    print()
