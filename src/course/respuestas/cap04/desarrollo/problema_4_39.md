*Planteo.*
El nodo izquierdo $L$ reúne el resistor de 10 Ω que baja con la fuente de 24 V (con el $+$ arriba), el resistor de 10 Ω horizontal hacia el nodo central $M$ y la fuente de 3 A de arriba, cuya flecha va del terminal $a$ hacia $L$.
De $M$ baja el resistor de 5 Ω y sale el de 16 Ω hacia el terminal $a$; la línea inferior es el terminal $b$.
$V_{Th}$ es $v_a$ a circuito abierto y $R_{Th}$ la resistencia entre $a$ y $b$ con las fuentes apagadas.

*Ecuaciones.*
Con $a$ abierto, los 3 A que la fuente saca de $a$ llegan a $a$ por el resistor de 16 Ω desde $M$: $v_a = v_M - 16 \cdot 3$.
LCK en $L$ (entran 3 A) y en $M$ (salen 3 A por el de 16 Ω):

$$
\begin{aligned}
\frac{v_L - 24}{10} + \frac{v_L - v_M}{10} &= 3 \\
\frac{v_M - v_L}{10} + \frac{v_M}{5} + 3 &= 0
\end{aligned}
$$

Con la fuente de 24 V en cortocircuito y la de 3 A abierta, se ve el resistor de 16 Ω en serie con el paralelo de 5 Ω y $10 + 10 = 20\,\Omega$:

$$
R_{Th} = 16 + 5 \parallel 20
$$

*Solución.*
La primera ecuación da $v_L = 27 + 0.5\, v_M$, y en la segunda $-2.7 + 0.25\, v_M = -3$, así que $v_M = -1.2\,\text{V}$ y $v_L = 26.4\,\text{V}$.

$$
V_{Th} = -1.2 - 48 = -49.2\,\text{V},
\qquad
R_{Th} = 16 + 4 = 20\,\Omega
$$

*Verificación.*
Con $a$ en cortocircuito con $b$, la LCK en $L$ no cambia y en $M$ el resistor de 16 Ω va a tierra: $(v_M - v_L)/10 + v_M/5 + v_M/16 = 0$.
La solución es $v_L = 31.32\,\text{V}$ y $v_M = 8.64\,\text{V}$, y por el corto pasan de $a$ a $b$ $8.64/16 - 3 = -2.46\,\text{A}$, igual a $V_{Th}/R_{Th} = -49.2/20$.
