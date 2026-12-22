*Planteo.*
La fuente $v_s$ (con el $+$ arriba) entrega $i_b$ por el resistor $R_1$ hacia el nodo $m$, del que baja $R_2$.
Entre $m$ y el terminal superior de la carga está la fuente de corriente dependiente $\beta i_b$, cuya flecha apunta hacia $m$; la carga $R_L$ va de ese terminal a la línea inferior, que es la referencia.
La resistencia de Thevenin vista desde la carga se busca con $v_s$ apagada y una fuente de tensión de prueba $v$ en lugar de $R_L$.

*Ecuaciones.*
El terminal de la carga sólo se une al resto de la red por la fuente $\beta i_b$, así que la corriente de prueba es $\beta i_b$.
Con $v_s$ en cortocircuito, la ley de Ohm en $R_1$ y la LCK en $m$ son

$$
i_b = -\frac{v_m}{R_1},
\qquad
i_b + \beta i_b = \frac{v_m}{R_2}
$$

*Solución.*
Con la primera en la segunda:

$$
v_m\left(\frac{1}{R_2} + \frac{1 + \beta}{R_1}\right) = 0
$$

El paréntesis es positivo, así que $v_m = 0$, $i_b = 0$ y la corriente de prueba $\beta i_b$ es nula para cualquier $v$:

$$
R_{Th} = \frac{v}{0} \to \infty
$$

La carga ve una fuente de corriente ideal: sólo hay equivalente de Norton, con conductancia nula.

*Verificación.*
Caso con carga: con $v_s$ encendida, la LCK en $m$ es $i_b(1 + \beta) = v_m/R_2$ con $i_b = (v_s - v_m)/R_1$, de donde

$$
i_b = \frac{v_s}{R_1 + (1 + \beta)R_2}
$$

que no depende de $R_L$.
La corriente de la carga, $\beta i_b$, es entonces la misma para cualquier $R_L$, que es el comportamiento de una fuente con resistencia interna infinita.
