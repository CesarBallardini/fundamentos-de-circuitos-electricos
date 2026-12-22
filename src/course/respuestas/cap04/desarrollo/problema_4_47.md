*Planteo.*
La fuente de 30 V (con el $+$ arriba) alimenta, a través del resistor de 12 Ω, el terminal $a$; de $a$ bajan hasta la línea inferior, que es el terminal $b$, el resistor de 60 Ω, sobre el que está $V_x$ con el $+$ arriba, y la fuente dependiente $2V_x$, con la flecha hacia abajo.
Como $V_x = v_a$, la fuente dependiente saca de $a$ una corriente proporcional a su propia tensión: se comporta como una conductancia de 2 S.

*Ecuaciones.*
A circuito abierto, LCK en $a$:

$$
\frac{v_a - 30}{12} + \frac{v_a}{60} + 2v_a = 0
$$

Con la fuente de 30 V en cortocircuito, la fuente dependiente sigue presente y, entre $a$ y $b$, quedan en paralelo 12 Ω, 60 Ω y la conductancia de 2 S:

$$
\frac{1}{R_{Th}} = \frac{1}{12} + \frac{1}{60} + 2
$$

*Solución.*
La suma de conductancias vale $0.08333 + 0.01667 + 2 = 2.1\,\text{S}$, así que

$$
V_{Th} = \frac{30/12}{2.1} = \frac{25}{21} = 1.1905\,\text{V},
\qquad
R_{Th} = \frac{1}{2.1} = \frac{10}{21} = 0.4762\,\Omega
$$

y el equivalente de Norton es

$$
I_N = \frac{V_{Th}}{R_{Th}} = 2.5\,\text{A},
\qquad
R_N = 0.4762\,\Omega
$$

*Verificación.*
Con $a$ unido a $b$, $V_x = 0$: el resistor de 60 Ω y la fuente dependiente no llevan corriente, y por el corto pasa toda la corriente del resistor de 12 Ω, $30/12 = 2.5\,\text{A}$, igual a $I_N$.
