# Matriz de 5 filas por 5 columnas

## Presentación

Para esta actividad desarrollé un programa en Python que permite ingresar 25 números enteros y guardarlos en una matriz de 5 filas por 5 columnas. Elegí trabajar con bucles anidados porque uno controla las filas y el otro permite recorrer cada columna.

Después de completar el ingreso de datos, el programa vuelve a recorrer la matriz y muestra los números organizados en forma de tabla. También incorporé una validación sencilla para evitar que el programa se cierre cuando el usuario escribe un dato que no sea un número entero.

## Objetivo

Aplicar arreglos bidimensionales, ingreso de datos por consola y bucles anidados para almacenar y presentar información de manera ordenada.

## Funcionamiento del programa

1. Se crea una matriz de 5 filas por 5 columnas.
2. Dos bucles anidados recorren las 25 posiciones.
3. El programa solicita un número entero para cada posición.
4. Cada número se almacena en la fila y columna correspondientes.
5. Al finalizar, la matriz completa se presenta en forma de tabla.

## Archivo principal

`matriz5x5.py`

## Ejecución

En una terminal ubicada dentro de la carpeta del proyecto se utiliza:

```bash
python matriz5x5.py
```

En algunos equipos con Windows también se puede utilizar:

```bash
py matriz5x5.py
```

## Conceptos aplicados

- Matrices o arreglos bidimensionales.
- Bucles `for` anidados.
- Ingreso de datos mediante `input()`.
- Conversión y validación de números enteros.
- Presentación organizada por filas y columnas.

## Evidencia

La carpeta `evidencia` contiene una imagen de la ejecución del programa con 25 valores de prueba y la matriz resultante.

## Enlace del repositorio

<https://github.com/neycerperez5-bot/matriz-5x5>
