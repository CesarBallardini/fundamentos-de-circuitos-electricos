*Planteo.*
La figura 5.105 es un amplificador de instrumentación de dos amplificadores.
$v_1$ entra a un no inversor con $R_1$ de la entrada inversora a tierra y $R_2$ de la salida $v_{o1}$ a esa entrada; $v_{o1}$ llega por $R_3$ a la entrada inversora del segundo amplificador, que tiene $R_4$ a la salida $v_o$ y $v_2$ en la entrada no inversora.
Se pide $v_o$ en función de $v_1$ y $v_2$, y la condición para que el circuito sea un restador; los amplificadores son ideales.

*Ecuaciones.*
Primera etapa, un no inversor:

$$
v_{o1} = \left(1 + \frac{R_2}{R_1}\right) v_1
$$

En la segunda, $v_n = v_p = v_2$, y la LCK en la entrada inversora iguala la corriente que llega por $R_3$ con la que sigue por $R_4$:

$$
\frac{v_{o1} - v_2}{R_3} = \frac{v_2 - v_o}{R_4}
\quad\Rightarrow\quad
v_o = \left(1 + \frac{R_4}{R_3}\right) v_2 - \frac{R_4}{R_3}\,v_{o1}
$$

*Solución.*

$$
v_o = \left(1 + \frac{R_4}{R_3}\right) v_2 - \frac{R_4}{R_3}\left(1 + \frac{R_2}{R_1}\right) v_1
$$

Para que sea un restador, los dos coeficientes tienen que ser iguales: $\dfrac{R_4}{R_3} + \dfrac{R_4R_2}{R_3R_1} = 1 + \dfrac{R_4}{R_3}$, es decir $\dfrac{R_4}{R_3} = \dfrac{R_1}{R_2}$, y entonces

$$
v_o = \left(1 + \frac{R_1}{R_2}\right)(v_2 - v_1)
$$

*Verificación.*
Con $R_1 = R_4 = 1\,\text{k}\Omega$ y $R_2 = R_3 = 4\,\text{k}\Omega$ se cumple $R_4/R_3 = R_1/R_2 = 1/4$, y la ganancia es $1 + 1/4 = 1.25$; con $v_1 = 0.3\,\text{V}$ y $v_2 = 1.1\,\text{V}$, $v_{o1} = 5 \cdot 0.3 = 1.5\,\text{V}$ y $v_o = 1.25 \cdot 1.1 - 0.25 \cdot 1.5 = 1\,\text{V} = 1.25 \cdot 0.8$.
La prueba de la respuesta simula ese caso en ngspice y obtiene 1 V.
