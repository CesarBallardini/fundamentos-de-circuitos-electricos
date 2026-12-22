*Planteo.*
La fuente de 12 V (con el $+$ arriba) alimenta, a través del resistor de 3 Ω, el nodo central $b$; $v_x$ es la tensión del resistor de 3 Ω, con el $+$ del lado de la fuente, así que $v_b = 12 - v_x$.
De $b$ baja el resistor de 8 Ω y sale el de 6 Ω hacia la fuente dependiente $2v_x$, con el $+$ arriba.
Las dos fuentes de tensión con su resistor en serie pasan a fuentes de corriente en paralelo, y queda un único nodo.

*Ecuaciones.*
La fuente de 12 V con 3 Ω pasa a $12/3 = 4\,\text{A}$ hacia $b$ con 3 Ω en paralelo; la dependiente con 6 Ω, a $2v_x/6 = v_x/3$ hacia $b$ con 6 Ω en paralelo.
LCK en $b$:

$$
4 + \frac{v_x}{3} = v_b \left(\frac{1}{3} + \frac{1}{8} + \frac{1}{6}\right) = 0.625\, v_b
$$

*Solución.*
Con $v_b = 12 - v_x$: $4 + v_x/3 = 7.5 - 0.625\, v_x$, es decir $0.958333\, v_x = 3.5$:

$$
v_x = \frac{84}{23} = 3.6522\,\text{V}
$$

*Verificación.*
En el circuito original, $v_b = 12 - 3.6522 = 8.3478\,\text{V}$ y la fuente dependiente vale $2v_x = 7.3043\,\text{V}$.
LCK en $b$: por el resistor de 3 Ω llegan $3.6522/3 = 1.21739\,\text{A}$, por el de 8 Ω bajan $8.3478/8 = 1.04348\,\text{A}$ y por el de 6 Ω salen $(8.3478 - 7.3043)/6 = 0.17391\,\text{A}$ hacia la fuente dependiente, que suman lo que llega.
Balance de potencia: la fuente de 12 V entrega $12 \cdot 1.21739 = 14.609\,\text{W}$; la dependiente, en la que la corriente entra por el $+$, absorbe $7.3043 \cdot 0.17391 = 1.270\,\text{W}$ y los resistores $4.446 + 8.711 + 0.181 = 13.338\,\text{W}$, en total 14.609 W.
