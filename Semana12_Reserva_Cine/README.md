# Tarea Semana 12: Reserva de un asiento en sala de cine

## Objetivo

Aplicar arreglos multidimensionales en Python mediante una matriz de 3 filas por 4 columnas que representa los 12 asientos de una sala de cine.

## Funcionamiento

- `0` representa un asiento libre.
- `1` representa un asiento reservado.
- El programa solicita una fila válida entre `0` y `2`.
- El programa solicita una columna válida entre `0` y `3`.
- El asiento seleccionado cambia de `0` a `1`.
- El estado completo de la sala se muestra como una tabla utilizando bucles anidados.
- Si el usuario escribe letras o un número fuera del rango permitido, el programa solicita nuevamente el dato.

## Archivo principal

`reserva_cine.py`

## Ejecución

Desde la carpeta `Semana12_Reserva_Cine`, ejecutar:

```bash
python reserva_cine.py
```

También puede ejecutarse en Windows con:

```bash
py reserva_cine.py
```

## Ejemplo

Si se reserva el asiento ubicado en la fila `1` y la columna `2`, el resultado es:

```text
Estado de la sala:
0 0 0 0
0 0 1 0
0 0 0 0
```
