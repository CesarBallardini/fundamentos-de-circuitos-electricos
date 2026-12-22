*Planteo.*
Del terminal $a$ baja el resistor de 10 Ω con la fuente de 30 V (con el $+$ arriba) y sale otro resistor de 10 Ω hacia el nodo central $M$.
En $M$ entra la fuente de 5 A desde abajo, con un resistor de 10 Ω en paralelo a tierra, y salen dos ramas hacia el terminal $b$: el resistor de 20 Ω del medio, y por arriba otro de 20 Ω seguido de la fuente de 20 V, con el $-$ arriba y el $+$ hacia $b$.
De $b$ baja un resistor de 10 Ω a la línea inferior, que se toma como referencia.
$V_{Th} = v_a - v_b$ a circuito abierto; ninguno de los dos terminales es la referencia.

*Ecuaciones.*
Por la rama superior circulan $(v_M - v_b + 20)/20$ de $M$ a $b$, porque la fuente de 20 V pone su $-$ a $v_b - 20$.
LCK en $a$, $M$ y $b$ a circuito abierto:

$$
\begin{aligned}
\frac{v_a - 30}{10} + \frac{v_a - v_M}{10} &= 0 \\
\frac{v_M - v_a}{10} + \frac{v_M}{10} + \frac{v_M - v_b}{20} + \frac{v_M - v_b + 20}{20} &= 5 \\
\frac{v_b - v_M}{20} - \frac{v_M - v_b + 20}{20} + \frac{v_b}{10} &= 0
\end{aligned}
$$

Con las fuentes apagadas, los dos resistores de 20 Ω quedan en paralelo (10 Ω) y todas las ramas valen 10 Ω: $a$–tierra, $a$–$M$, $M$–tierra, $M$–$b$ y $b$–tierra.
Es un puente equilibrado entre $a$ y $b$, con $M$ y tierra en los vértices medios: por el resistor de $M$ a tierra no circula corriente y

$$
R_{Th} = (10 + 10) \parallel (10 + 10)
$$

*Solución.*
Las ecuaciones ordenadas son $0.2v_a - 0.1v_M = 3$, $-0.1v_a + 0.3v_M - 0.1v_b = 4$ y $-0.1v_M + 0.2v_b = 1$, y su solución es $v_a = 30\,\text{V}$, $v_M = 30\,\text{V}$ y $v_b = 20\,\text{V}$:

$$
V_{Th} = 30 - 20 = 10\,\text{V},
\qquad
R_{Th} = 10\,\Omega
$$

*Verificación.*
Con $a$ y $b$ unidos por un conductor, se agrega su corriente $I_{sc}$ de $a$ a $b$ como incógnita y la condición $v_a = v_b$; el sistema da $v_a = v_b = 25\,\text{V}$, $v_M = 30\,\text{V}$ e $I_{sc} = 1\,\text{A}$, igual a $V_{Th}/R_{Th} = 10/10$.
