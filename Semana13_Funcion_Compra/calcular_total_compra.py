"""Programa para calcular el total de una compra."""


def calcular_total(precio, cantidad):
    """Calcula y devuelve el total que debe pagarse por los productos."""
    total = precio * cantidad
    return total


if __name__ == "__main__":
    try:
        precio_producto = float(input("Ingrese el precio del producto: $"))
        cantidad_productos = int(input("Ingrese la cantidad de productos: "))

        if precio_producto < 0 or cantidad_productos < 0:
            print("El precio y la cantidad no pueden ser negativos.")
        else:
            total_compra = calcular_total(precio_producto, cantidad_productos)
            print(f"El total de la compra es: ${total_compra:.2f}")
    except ValueError:
        print("Error: ingrese valores numéricos válidos.")
