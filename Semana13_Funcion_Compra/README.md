# Semana 13: Función basada en un problema de la vida real

## Problema seleccionado

En una tienda se necesita calcular cuánto debe pagar un cliente según el precio de un producto y la cantidad que desea comprar.

## Objetivo

Utilizar una función en Python que reciba dos parámetros, realice un cálculo y devuelva el resultado para mostrarlo desde el bloque principal del programa.

## Archivo principal

`calcular_total_compra.py`

## Funcionamiento

La función `calcular_total(precio, cantidad)` recibe el precio del producto y la cantidad comprada. Dentro de la función se multiplican ambos valores y el resultado se devuelve mediante `return`.

El programa principal solicita los datos al usuario, llama a la función y muestra el total de la compra en la consola. También verifica que los valores no sean negativos y controla las entradas que no sean numéricas.

## Ejecución

Desde la carpeta `Semana13_Funcion_Compra`, ejecutar:

```bash
python calcular_total_compra.py
```

En Windows también puede utilizarse:

```bash
py calcular_total_compra.py
```

## Ejemplo de ejecución

```text
Ingrese el precio del producto: $10
Ingrese la cantidad de productos: 3
El total de la compra es: $30.00
```
