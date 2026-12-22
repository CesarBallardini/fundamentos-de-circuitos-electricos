*Planteo.*
En la figura 5.90 las dos entradas no inversoras van a tierra.
La entrada inversora $n_1$ del primer amplificador recibe $v_i$ por $R_1$, su propia salida $v_{o1}$ por $R_2$ y la salida final $v_o$ por $R_3$.
La entrada inversora $n_2$ del segundo recibe $v_{o1}$ por $R_5$, $v_i$ por $R_6$ (el conductor de $R_6$ pasa con un puente sobre el de tierra) y $v_o$ por $R_4$.
Se pide $v_o/v_i$ en letras, con amplificadores ideales.

*Ecuaciones.*
Las dos entradas inversoras son tierras virtuales; la LCK en cada una da

$$
\frac{v_i}{R_1} + \frac{v_{o1}}{R_2} + \frac{v_o}{R_3} = 0,
\qquad
\frac{v_{o1}}{R_5} + \frac{v_i}{R_6} + \frac{v_o}{R_4} = 0
$$

*Solución.*
De la primera, $v_{o1} = -R_2\,(v_i/R_1 + v_o/R_3)$; en la segunda:

$$
v_o\left(\frac{1}{R_4} - \frac{R_2}{R_3R_5}\right) = v_i\left(\frac{R_2}{R_1R_5} - \frac{1}{R_6}\right)
$$

Al multiplicar los dos paréntesis por $R_1R_3R_4R_5R_6$:

$$
\frac{v_o}{v_i} = \frac{R_3R_4\,(R_2R_6 - R_1R_5)}{R_1R_6\,(R_3R_5 - R_2R_4)}
$$

*Verificación.*
Con $R_1, \ldots, R_6 = 1, \ldots, 6\,\text{k}\Omega$ la fórmula da $12 \cdot 7/(6 \cdot 7) = 2$.
Con $v_i = 1\,\text{V}$ y $v_o = 2\,\text{V}$, la primera ecuación da $v_{o1} = -2\,(1 + 2/3) = -3.333333\,\text{V}$, y en $n_2$ llegan $-0.666667 + 0.166667 + 0.5 = 0\,\text{mA}$, como debe ser.
La prueba de la respuesta simula el circuito en ngspice con esos valores y obtiene la misma ganancia.
