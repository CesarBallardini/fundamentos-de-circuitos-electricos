*Planteo.*
La fuente de 20 V (con el $+$ arriba) alimenta, a través del resistor de 10 Ω, el terminal $a$, del que baja otro resistor de 10 Ω.
El resistor de 6 Ω une $a$ con el terminal $b$, y $i_x$ circula por él de $b$ hacia $a$; de $b$ bajan el resistor de 5 Ω y la fuente de 2 A, que inyecta su corriente en $b$.
Se retira el resistor de 6 Ω, se calcula el equivalente de Thevenin entre $a$ y $b$ y con él $i_x$.

*Ecuaciones.*
Sin el resistor de 6 Ω, los dos lados quedan separados: $a$ es el punto medio de un divisor de tensión y $b$ recibe los 2 A sobre el resistor de 5 Ω:

$$
v_a = 20 \cdot \frac{10}{10 + 10},
\qquad
v_b = 2 \cdot 5,
\qquad
V_{Th} = v_a - v_b
$$

Con la fuente de 20 V en cortocircuito y la de 2 A abierta:

$$
R_{Th} = 10 \parallel 10 + 5
$$

*Solución.*
$v_a = 10\,\text{V}$ y $v_b = 10\,\text{V}$, así que

$$
V_{Th} = 0\,\text{V},
\qquad
R_{Th} = 10\,\Omega
$$

Con el resistor de 6 Ω de vuelta, la corriente de $b$ a $a$ es

$$
i_x = \frac{v_b - v_a}{R_{Th} + 6} = \frac{-V_{Th}}{16} = 0\,\text{A}
$$

*Verificación.*
En el circuito completo, $v_a = v_b = 10\,\text{V}$ cumple las dos LCK: en $a$, $(10 - 20)/10 + 10/10 + 0 = 0$; en $b$, $0 + 10/5 = 2\,\text{A}$, lo que inyecta la fuente.
Como el sistema nodal tiene una única solución, es esa, y por el resistor de 6 Ω no circula corriente.
