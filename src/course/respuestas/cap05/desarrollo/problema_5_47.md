*Planteo.*
La figura 5.79 es un amplificador de diferencia: $v_1 = 1\,\text{V}$ llega por 2 kΩ a la entrada inversora, que se une a la salida por 30 kΩ; $v_2 = 2\,\text{V}$ alimenta el divisor de 2 kΩ y 20 kΩ, cuyo punto medio es la entrada no inversora.
Se pide $v_o$, con el amplificador ideal: no entra corriente por sus entradas y $v_n = v_p$.

*Ecuaciones.*
Como la entrada no inversora no toma corriente, el divisor fija

$$
v_p = 2 \cdot \frac{20}{2 + 20} = \frac{20}{11} = 1.818182\,\text{V} = v_n
$$

La LCK en la entrada inversora iguala la corriente que llega por 2 kΩ con la que sigue por 30 kΩ:

$$
\frac{v_1 - v_n}{2\,\text{k}\Omega} = \frac{v_n - v_o}{30\,\text{k}\Omega}
\quad\Rightarrow\quad
v_o = \left(1 + \frac{30}{2}\right) v_n - \frac{30}{2}\,v_1
$$

*Solución.*

$$
v_o = 16 \cdot 1.818182 - 15 \cdot 1 = 29.090909 - 15 = 14.0909\,\text{V}
$$

*Verificación.*
Por la LCK en la entrada inversora: por el resistor de 2 kΩ circulan $(1 - 1.818182)/2 = -0.409091\,\text{mA}$, que en 30 kΩ producen $-12.272727\,\text{V}$, así que $v_o = 1.818182 + 12.272727 = 14.0909\,\text{V}$.
Por superposición: $v_1$ sola da $-15 \cdot 1 = -15\,\text{V}$ y $v_2$ sola, $16 \cdot 1.818182 = 29.0909\,\text{V}$; la suma es 14.0909 V.
La netlist de la caja simula el circuito y da el mismo valor.
