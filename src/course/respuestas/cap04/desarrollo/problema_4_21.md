*Planteo.*
La fuente de 12 V (con el $+$ arriba) entrega $i_o$ por el resistor de 6 Ω hacia el nodo superior derecho, del que baja el resistor de 3 Ω, sobre el que está $v_o$ con el $+$ arriba; la fuente de 2 A inyecta su corriente en ese mismo nodo desde abajo.
La fuente de 12 V con el resistor de 6 Ω en serie se transforma en una fuente de corriente con el resistor en paralelo.

*Ecuaciones.*
La transformación da una fuente de $12/6 = 2\,\text{A}$ hacia el nodo, con 6 Ω en paralelo; queda un único nodo con dos fuentes de corriente y dos resistores en paralelo:

$$
I = 2 + 2 = 4\,\text{A},
\qquad
R = 6 \parallel 3 = 2\,\Omega
$$

*Solución.*

$$
v_o = 4 \cdot 2 = 8\,\text{V}
$$

La corriente $i_o$ no existe en el circuito transformado: se vuelve al original, donde circula por el resistor de 6 Ω:

$$
i_o = \frac{12 - v_o}{6} = \frac{4}{6} = 0.6667\,\text{A}
$$

*Verificación.*
LCK en el nodo de $v_o$ del circuito original: llegan $i_o = 0.6667\,\text{A}$ y 2 A, y bajan por el resistor de 3 Ω $8/3 = 2.6667\,\text{A}$.
Balance de potencia: la fuente de 12 V entrega $12 \cdot 0.6667 = 8\,\text{W}$ y la de 2 A, $8 \cdot 2 = 16\,\text{W}$; los resistores absorben $6 \cdot 0.6667^2 + 8^2/3 = 2.667 + 21.333 = 24\,\text{W}$.
