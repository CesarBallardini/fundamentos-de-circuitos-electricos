*Planteo.*
El enunciado pide la tensión sin nombrarla: se dan $V_x$, la única rotulada, y la del resistor de 10 Ω vertical.
La fuente de 40 V (con el $+$ arriba) alimenta, a través del resistor de 8 Ω, el nodo $b$; $V_x$ es la tensión del resistor de 8 Ω, con el $+$ del lado de la fuente, así que $V_x = 40 - v_b$.
De $b$ salen hacia el nodo $c$ el resistor de 10 Ω horizontal y, por arriba, la fuente de 3 A, con la flecha hacia $c$.
De $c$ baja el resistor de 10 Ω vertical, y la fuente dependiente $2V_x$ inyecta su corriente en $c$ desde abajo.

*Ecuaciones.*
La fuente de 40 V con 8 Ω en serie pasa a $40/8 = 5\,\text{A}$ hacia $b$, con 8 Ω en paralelo.
La fuente de 3 A con el resistor de 10 Ω horizontal en paralelo pasa a una fuente de $3 \cdot 10 = 30\,\text{V}$ en serie con 10 Ω, con el $+$ hacia $c$; la corriente de la rama de $b$ a $c$ es $(v_b + 30 - v_c)/10$.
La fuente dependiente se deja como está, con $V_x = 40 - v_b$ del circuito original.
LCK en $b$ y en $c$:

$$
\begin{aligned}
5 &= \frac{v_b}{8} + \frac{v_b + 30 - v_c}{10} \\
\frac{v_b + 30 - v_c}{10} + 2(40 - v_b) &= \frac{v_c}{10}
\end{aligned}
$$

*Solución.*
Ordenadas, las ecuaciones son $0.225\,v_b - 0.1\,v_c = 2$ y $-1.9\,v_b - 0.2\,v_c = -83$, y su solución es

$$
v_b = 37.0213\,\text{V},
\qquad
v_c = \frac{2975}{47} = 63.2979\,\text{V}
$$

así que

$$
V_x = 40 - 37.0213 = \frac{140}{47} = 2.9787\,\text{V}
$$

y la tensión del resistor de 10 Ω vertical, con el $+$ arriba, es $v_c = 63.2979\,\text{V}$.

*Verificación.*
Balance de potencia en el circuito original: por el resistor de 8 Ω pasan $V_x/8 = 0.37234\,\text{A}$ y por el de 10 Ω horizontal $(v_b - v_c)/10 = -2.62766\,\text{A}$.
La fuente de 40 V entrega $40 \cdot 0.37234 = 14.894\,\text{W}$, la de 3 A $3 (v_c - v_b) = 78.830\,\text{W}$ y la dependiente $2V_x \cdot v_c = 5.95745 \cdot 63.2979 = 377.094\,\text{W}$: en total, 470.817 W.
Los resistores absorben $8 \cdot 0.37234^2 + 10 \cdot 2.62766^2 + 63.2979^2/10 = 1.109 + 69.046 + 400.662 = 470.817\,\text{W}$.
