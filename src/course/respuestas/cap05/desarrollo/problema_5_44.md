*Planteo.*
En la figura 5.78 las entradas $v_1$ y $v_2$ llegan, por $R_1$ y $R_2$, a la entrada no inversora; la entrada inversora va a tierra por $R_3$ y a la salida por $R_4$.
Se pide demostrar que $v_o = \dfrac{R_3 + R_4}{R_3\,(R_1 + R_2)}\,(R_2 v_1 + R_1 v_2)$, con el amplificador ideal.
Es el mismo circuito del problema 5.34.

*Ecuaciones.*
La entrada no inversora no toma corriente, así que la LCK en ella es

$$
\frac{v_1 - v_p}{R_1} + \frac{v_2 - v_p}{R_2} = 0
$$

En la entrada inversora, el divisor $R_4$–$R_3$ sin carga da $v_n = v_o R_3/(R_3 + R_4)$, y $v_n = v_p$.

*Solución.*
De la LCK:

$$
v_p = \frac{R_2 v_1 + R_1 v_2}{R_1 + R_2}
$$

y del divisor:

$$
v_o = \frac{R_3 + R_4}{R_3}\,v_p = \frac{R_3 + R_4}{R_3\,(R_1 + R_2)}\,(R_2 v_1 + R_1 v_2)
$$

que es la expresión pedida.

*Verificación.*
Con $R_1 = 10$, $R_2 = 20$, $R_3 = 10$, $R_4 = 30\,\text{k}\Omega$, $v_1 = 1\,\text{V}$ y $v_2 = 2\,\text{V}$, paso a paso: $v_p = (20 + 20)/30 = 1.333333\,\text{V}$ y $v_o = 4 \cdot 1.333333 = 5.333333\,\text{V}$; la fórmula da $40/(10 \cdot 30) \cdot (20 + 20) = 5.333333\,\text{V}$.
Con $v_1 = v_2 = v$ la fórmula se reduce a $(1 + R_4/R_3)\,v$, el no inversor.
