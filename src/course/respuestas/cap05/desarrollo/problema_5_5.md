*Planteo.*
La figura 5.44 es un seguidor de tensión: la fuente $v_i$ va a la entrada no inversora y la salida está unida a la inversora, de modo que $v_n = v_o$.
Se usa el modelo no ideal: $R_i = 10\,\text{k}\Omega$ entre las dos entradas, la fuente controlada $A v_d$, con $A = 10^5$ y $v_d = v_p - v_n = v_i - v_o$, y $R_o = 100\,\Omega$ en serie con la salida; la salida no tiene carga.
Se pide la ganancia $v_o/v_i$.

*Ecuaciones.*
En el nodo de salida concurren $R_i$, que viene de la entrada no inversora, y $R_o$, que viene de la fuente controlada; sin carga, la suma de las corrientes que llegan es cero:

$$
\frac{v_i - v_o}{R_i} + \frac{A\,(v_i - v_o) - v_o}{R_o} = 0
$$

*Solución.*
Al multiplicar por $R_o$ y agrupar:

$$
v_i\left(A + \frac{R_o}{R_i}\right) = v_o\left(1 + A + \frac{R_o}{R_i}\right)
\quad\Rightarrow\quad
\frac{v_o}{v_i} = \frac{A + R_o/R_i}{1 + A + R_o/R_i}
$$

Con $R_o/R_i = 100/10^4 = 0.01$:

$$
\frac{v_o}{v_i} = \frac{100\,000.01}{100\,001.01} = 0.999990000101
$$

La ganancia queda 9.9999 partes por millón por debajo de la del seguidor ideal, que es 1.

*Verificación.*
La misma ganancia se escribe $1 - 1/(1 + A + R_o/R_i) = 1 - 1/100\,001.01 = 1 - 9.99990 \times 10^{-6}$, que coincide.
Si $A \to \infty$, el cociente tiende a 1, la ganancia del seguidor ideal.
La respuesta impresa en el apéndice G, 0.9999990, corresponde a $A = 10^6$; con $A = 10^5$ resulta 0.9999900.
La netlist de la caja simula el modelo con $v_i = 1\,\text{V}$ y da la misma ganancia.
