*Planteo.*
Una fuente $V_s$ alimenta un circuito lineal sin fuentes propias, y $V_o$ es la tensión de salida sobre una carga.
La tabla da cuatro experimentos: en el primero se conocen la entrada y la salida, y en los otros sólo una de las dos.
Errata del enunciado: el encabezado de la tabla repite Vs en la columna de salida; la columna es $V_o$.

*Ecuaciones.*
Por la linealidad, sin fuentes internas la salida es proporcional a la entrada, $V_o = k V_s$, y el primer experimento fija la constante:

$$
k = \frac{V_o}{V_s} = \frac{4\,\text{V}}{12\,\text{V}} = \frac{1}{3}
$$

*Solución.*
Experimento 2: $V_s = V_o/k = 16 \cdot 3 = 48\,\text{V}$.
Experimento 3: $V_o = k V_s = 1/3 = 0.3333\,\text{V}$.
Experimento 4: $V_s = -2 \cdot 3 = -6\,\text{V}$; el signo de la salida acompaña al de la entrada.

*Verificación.*
Las cuatro filas completas cumplen $V_o/V_s = 1/3$: $4/12$, $16/48$, $0.3333/1$ y $-2/-6$.
La aditividad da otra comprobación: la suma de las entradas de los experimentos 2 y 4, $48 - 6 = 42\,\text{V}$, produce la suma de las salidas, $16 - 2 = 14\,\text{V}$, que es $42/3$.
