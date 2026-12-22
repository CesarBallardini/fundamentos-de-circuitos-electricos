*Planteo.*
Se pide un amplificador de diferencia de ganancia 2 en el que cada entrada presente 10 kΩ en modo común, es decir, cuando las dos entradas valen lo mismo.
El esquema muestra el circuito: $v_1$ llega por $R_1$ a la entrada inversora, $R_2$ la une con la salida, $v_2$ llega por $R_3$ a la entrada no inversora $p$ y $R_4$ va de $p$ a tierra.
El amplificador es ideal.

*Ecuaciones.*
Con $R_3 = R_1$ y $R_4 = R_2$, el divisor da $v_p = v_2 R_2/(R_1 + R_2) = v_n$, y la LCK en la entrada inversora lleva a

$$
v_o = \frac{R_2}{R_1}\,(v_2 - v_1)
$$

En modo común, $v_1 = v_2 = v$: la fuente $v_2$ ve $R_3 + R_4$ en serie, y por $R_1$ circula

$$
\frac{v - v_n}{R_1} = \frac{v}{R_1}\left(1 - \frac{R_2}{R_1 + R_2}\right) = \frac{v}{R_1 + R_2}
$$

de modo que $v_1$ ve también $R_1 + R_2$.

*Solución.*
La ganancia pide $R_2 = 2R_1$ y la resistencia en modo común, $R_1 + R_2 = 3R_1 = 10\,\text{k}\Omega$:

$$
R_1 = R_3 = \frac{10}{3} = 3.333333\,\text{k}\Omega,
\qquad
R_2 = R_4 = \frac{20}{3} = 6.666667\,\text{k}\Omega
$$

Si la especificación se lee como la resistencia $R_1$ de cada entrada, el diseño es $R_1 = R_3 = 10\,\text{k}\Omega$ y $R_2 = R_4 = 20\,\text{k}\Omega$, con la misma ganancia.

*Verificación.*
Con $v_1 = v_2 = 1\,\text{V}$: $v_p = v_n = 2/3\,\text{V}$, por $R_1$ circulan $(1 - 2/3)/3.333333 = 0.1\,\text{mA}$ y la resistencia que ve $v_1$ es $1\,\text{V}/0.1\,\text{mA} = 10\,\text{k}\Omega$; la salida vale $0$, como corresponde a una entrada diferencial nula.
La netlist de la caja simula ese caso y da 10 kΩ.
La respuesta impresa en el apéndice G, $R_1 = R_3 = 10\,\text{k}\Omega$ y $R_2 = R_4 = 20\,\text{k}\Omega$, toma como resistencia de entrada $R_1$; en modo común cada fuente vería con ella $10 + 20 = 30\,\text{k}\Omega$.
