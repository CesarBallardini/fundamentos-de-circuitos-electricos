*Planteo.*
En la figura 5.102 la fuente de 5 V pasa por el divisor de 20 kΩ y 10 kΩ a la entrada no inversora del primer amplificador, cuya salida es $v_o$.
Su entrada inversora, el nodo $X$, recibe 1 V por 20 kΩ y se une por 10 kΩ al nodo $Y$, la salida del segundo amplificador.
El segundo es un inversor: recibe $v_o$ por 100 kΩ en su entrada inversora, que se une a $Y$ por 40 kΩ; su entrada no inversora va a tierra.
Se pide $v_o$; el libro pide PSpice y aquí se usa ngspice, con amplificadores ideales.

*Ecuaciones.*
El divisor fija $v_p$ del primer amplificador, y con $v_X = v_p$:

$$
v_X = 5 \cdot \frac{10}{20 + 10} = \frac{5}{3}\,\text{V}
$$

La entrada inversora no toma corriente; la LCK en $X$ iguala la corriente que llega por 20 kΩ con la que sigue por 10 kΩ hacia $Y$:

$$
\frac{1 - v_X}{20} = \frac{v_X - v_Y}{10}
$$

El inversor da $v_Y = -(40/100)\,v_o = -0.4\,v_o$.

*Solución.*

$$
\frac{1 - 5/3}{20} = -\frac{1}{30} = \frac{5/3 - v_Y}{10}
\quad\Rightarrow\quad
v_Y = 2\,\text{V},
\qquad
v_o = -\frac{v_Y}{0.4} = -5\,\text{V}
$$

El lazo pasa por dos inversiones y llega a la entrada inversora: la realimentación total es positiva, así que el punto hallado es inestable en un circuito real: un amplificador real llega a la saturación negativa, cerca de −15 V con alimentación de ±15 V.

*Verificación.*
En la entrada inversora del inversor (a 0 V) llegan $-5/100 = -0.05\,\text{mA}$ desde $v_o$, y siguen por 40 kΩ: $v_Y = 0 - (-0.05)(40) = 2\,\text{V}$, el valor hallado.
La netlist de la caja, con amplificadores de ganancia finita, da el mismo punto de equilibrio, −5 V, porque el análisis de continua no ve la inestabilidad.
La respuesta impresa en el apéndice G, −14.61 V, es la salida saturada de una simulación con alimentación de ±15 V; aquí se da −5 V, el punto de equilibrio del modelo ideal.
