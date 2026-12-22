*Planteo.*
Se pide un amplificador inversor de ganancia $-15$.
El esquema muestra el circuito elegido: la entrada $v_s$ llega por $R_1$ a la entrada inversora, $R_f$ une esa entrada con la salida y la entrada no inversora va a tierra.
Con el amplificador ideal, la entrada inversora es una tierra virtual.

*Ecuaciones.*
La corriente $v_s/R_1$ que llega a la tierra virtual sigue entera por $R_f$:

$$
\frac{v_s}{R_1} = \frac{0 - v_o}{R_f}
\quad\Rightarrow\quad
\frac{v_o}{v_s} = -\frac{R_f}{R_1} = -15
$$

*Solución.*
Sólo el cociente está fijado: $R_f = 15R_1$.
Con $R_1 = 10\,\text{k}\Omega$, que es también la resistencia de entrada que ve la fuente, $R_f = 150\,\text{k}\Omega$.
Los dos son valores normalizados; cualquier par con $R_f = 15R_1$ sirve.

*Verificación.*
Con $v_s = 1\,\text{V}$, por $R_1$ circulan 0.1 mA y la salida queda en $-150\,\text{k}\Omega \cdot 0.1\,\text{mA} = -15\,\text{V}$.
La netlist de la caja simula el circuito diseñado con $v_s = 1\,\text{V}$ y da $v_o/v_s = -15$.
Con la ganancia de lazo abierto del 741, $A = 2 \times 10^5$, la ganancia sería $-15/[1 + (1 + 15)/A] = -14.9988$, a 0.008 % del valor pedido.
