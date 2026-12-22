*Planteo.*
La fuente de 50 V (con el $+$ arriba) alimenta dos columnas entre el conductor superior y el inferior: a la izquierda, 70 Ω arriba y 20 Ω abajo; a la derecha, 30 Ω arriba y 5 Ω abajo.
Un conductor horizontal une los puntos medios de las dos columnas, y por él circula $I_o$ de izquierda a derecha; $V_o$ es la tensión del resistor de 5 Ω, con el $+$ arriba.
Ese conductor hace de los dos puntos medios un solo nodo $M$: los resistores de 70 Ω y 30 Ω quedan en paralelo entre el conductor superior y $M$, y los de 20 Ω y 5 Ω en paralelo entre $M$ y el inferior.

*Ecuaciones.*
Divisor de tensión entre los dos paralelos, y LCK en el punto medio de la columna izquierda:

$$
V_o = 50 \cdot \frac{20 \parallel 5}{70 \parallel 30 + 20 \parallel 5},
\qquad
I_o = \frac{50 - V_o}{70} - \frac{V_o}{20}
$$

*Solución.*
$70 \parallel 30 = 2100/100 = 21\,\Omega$ y $20 \parallel 5 = 100/25 = 4\,\Omega$:

$$
V_o = 50 \cdot \frac{4}{25} = 8\,\text{V},
\qquad
I_o = \frac{42}{70} - \frac{8}{20} = 0.6 - 0.4 = 0.2\,\text{A}
$$

*Verificación.*
LCK en el punto medio de la columna derecha: entran $I_o + 42/30 = 0.2 + 1.4 = 1.6\,\text{A}$ y salen por el de 5 Ω $8/5 = 1.6\,\text{A}$.
Balance de potencia: la fuente entrega $50 \cdot (0.6 + 1.4) = 100\,\text{W}$, y los resistores absorben $42^2/70 + 42^2/30 + 8^2/20 + 8^2/5 = 25.2 + 58.8 + 3.2 + 12.8 = 100\,\text{W}$.
