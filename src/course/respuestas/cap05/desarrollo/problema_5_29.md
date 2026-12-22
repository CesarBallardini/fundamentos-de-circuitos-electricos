*Planteo.*
En la figura 5.67 la fuente $v_i$ alimenta, por $R_1$, un resistor $R_2$ a tierra; la tensión de $R_2$ va a la entrada no inversora.
La entrada inversora va a tierra por $R_1$ y a la salida por $R_2$.
Se pide la ganancia $v_o/v_i$ con el amplificador ideal.

*Ecuaciones.*
La entrada no inversora no toma corriente, así que el par de entrada es un divisor sin carga:

$$
v_p = \frac{R_2}{R_1 + R_2}\,v_i
$$

El resto es un amplificador no inversor con $R_1$ a tierra y $R_2$ de realimentación:

$$
v_o = \left(1 + \frac{R_2}{R_1}\right) v_p
$$

*Solución.*

$$
v_o = \frac{R_1 + R_2}{R_1} \cdot \frac{R_2}{R_1 + R_2}\,v_i
\quad\Rightarrow\quad
\frac{v_o}{v_i} = \frac{R_2}{R_1}
$$

*Verificación.*
Con $R_1 = R_2$, el divisor da $v_i/2$ y el no inversor la duplica: ganancia 1, como da la fórmula.
Con $R_1 = 10\,\text{k}\Omega$ y $R_2 = 30\,\text{k}\Omega$: $v_p = 0.75\,v_i$ y $v_o = 4 \cdot 0.75\,v_i = 3\,v_i = (30/10)\,v_i$.
