*Planteo.*
Se pide un amplificador no inversor de ganancia 10.
El esquema muestra el circuito elegido: la entrada $v_i$ va a la entrada no inversora, $R_1$ une la entrada inversora con tierra y $R_f$ la une con la salida.
Con el amplificador ideal, $v_n = v_p = v_i$.

*Ecuaciones.*
La corriente $v_i/R_1$ de $R_1$ llega por $R_f$ desde la salida:

$$
\frac{v_o - v_i}{R_f} = \frac{v_i}{R_1}
\quad\Rightarrow\quad
\frac{v_o}{v_i} = 1 + \frac{R_f}{R_1} = 10
$$

*Solución.*
Sólo el cociente está fijado: $R_f = 9R_1$.
Con $R_1 = 10\,\text{k}\Omega$, $R_f = 90\,\text{k}\Omega$; cualquier par con $R_f = 9R_1$ sirve.

*Verificación.*
Con $v_i = 1\,\text{V}$, por $R_1$ circulan 0.1 mA, que en $R_f$ producen 9 V: $v_o = 1 + 9 = 10\,\text{V}$.
Con la ganancia de lazo abierto del 741, $A = 2 \times 10^5$, la ganancia sería $10/(1 + 10/A) = 9.9995$.
La netlist de la caja simula el circuito diseñado con $v_i = 1\,\text{V}$ y da $v_o/v_i = 10$.
