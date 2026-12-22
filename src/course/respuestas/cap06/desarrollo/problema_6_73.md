*Planteo.*
En la figura 6.90, la entrada inversora tiene un resistor $R$ hacia tierra (por el conductor de la izquierda) y otro $R$ desde la salida: con la entrada no inversora en $v_p$, es un no inversor de ganancia 2.
La entrada no inversora está en un nodo $p$ con el capacitor $C$ hacia tierra, un resistor $R$ desde la fuente $v_i$ y otro $R$ desde la salida.
Se pide demostrar que el circuito es un integrador no inversor.

*Ecuaciones.*
Con el amplificador ideal, la entrada inversora sigue a $v_p$ y el divisor $R$–$R$ da

$$
v_o = 2v_p
$$

La LCK en $p$ (la entrada no inversora no toma corriente):

$$
\frac{v_i - v_p}{R} + \frac{v_o - v_p}{R} = C\,\frac{dv_p}{dt}
$$

*Solución.*
Como $v_o - v_p = v_p$, los términos en $v_p$ se cancelan:

$$
\frac{v_i}{R} = C\,\frac{dv_p}{dt}
\quad\Rightarrow\quad
v_p = \frac{1}{RC}\int_0^t v_i\,dt
$$

y con el capacitor descargado al comienzo,

$$
v_o = \frac{2}{RC}\int_0^t v_i\,dt
$$

una integral de la entrada sin cambio de signo.

*Verificación.*
Con $v_i = V$ constante, $v_p$ crece en rampa; la corriente que llega a $p$ desde la fuente, $(V - v_p)/R$, más la que llega desde la salida, $(2v_p - v_p)/R = v_p/R$, suma $V/R$ en todo instante: la corriente del capacitor no depende de $v_p$ y la rampa es exacta.
Unidades: $RC$ en segundos por una integral en V·s da volts.
