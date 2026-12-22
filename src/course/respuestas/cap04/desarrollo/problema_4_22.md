*Planteo.*
A la izquierda, la fuente de 2 A, con la flecha hacia abajo, saca su corriente del nodo superior $T$, del que también baja un resistor de 5 Ω; otro resistor de 5 Ω une $T$ con el nodo central $M$.
De $M$ baja el resistor de 4 Ω, con $i$ hacia abajo, y sale el de 10 Ω hacia la fuente de 20 V, con el $+$ arriba.
Las dos fuentes se llevan, con transformaciones, a fuentes de corriente que entran a $M$.

*Ecuaciones.*
Lado izquierdo: la fuente de 2 A con 5 Ω en paralelo pasa a una fuente de $2 \cdot 5 = 10\,\text{V}$ en serie con 5 Ω, con el $+$ abajo (la corriente sale de $T$); sumado el otro resistor de 5 Ω, queda una fuente de $-10\,\text{V}$ hacia $M$ en serie con 10 Ω, que vuelve a ser una fuente de corriente:

$$
\frac{-10\,\text{V}}{10\,\Omega} = -1\,\text{A} \text{ hacia } M, \text{ con } 10\,\Omega \text{ en paralelo}
$$

Lado derecho: la fuente de 20 V con 10 Ω en serie pasa a $20/10 = 2\,\text{A}$ hacia $M$, con 10 Ω en paralelo.

*Solución.*
En $M$ quedan $-1 + 2 = 1\,\text{A}$ sobre $10 \parallel 10 \parallel 4 = 1/(0.1 + 0.1 + 0.25) = 2.2222\,\Omega$:

$$
v_M = 1 \cdot 2.2222 = 2.2222\,\text{V},
\qquad
i = \frac{v_M}{4} = \frac{5}{9} = 0.5556\,\text{A}
$$

*Verificación.*
Por análisis nodal en el circuito original, LCK en $T$ y en $M$:

$$
\begin{aligned}
2 + \frac{v_T}{5} + \frac{v_T - v_M}{5} &= 0 \\
\frac{v_M - v_T}{5} + \frac{v_M}{4} + \frac{v_M - 20}{10} &= 0
\end{aligned}
$$

La solución es $v_T = -3.8889\,\text{V}$ y $v_M = 2.2222\,\text{V}$, la misma tensión de $M$ que con las transformaciones.
