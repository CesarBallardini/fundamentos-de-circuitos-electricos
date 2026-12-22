*Planteo.*
La fuente de 50 V (con el $+$ arriba) alimenta, a través del resistor de 10 Ω, el nodo $a$, del que baja el resistor de 40 Ω.
El resistor de 12 Ω une $a$ con el nodo $b$, y $v_x$ es su tensión, con el $+$ en $a$.
En $b$ entra la fuente de 8 A desde abajo y sale el resistor de 20 Ω hacia la fuente de 40 V, con el $+$ arriba.
Se reducen con transformaciones los dos lados del resistor de 12 Ω hasta que queda un único lazo.

*Ecuaciones.*
Lado izquierdo: 50 V con 10 Ω pasan a $50/10 = 5\,\text{A}$ con 10 Ω en paralelo; con el de 40 Ω, $10 \parallel 40 = 8\,\Omega$, y de vuelta a fuente de tensión, $5 \cdot 8 = 40\,\text{V}$ en serie con 8 Ω.
Lado derecho: 40 V con 20 Ω pasan a $40/20 = 2\,\text{A}$ hacia $b$ con 20 Ω en paralelo; sumada la de 8 A, quedan 10 A con 20 Ω, es decir $10 \cdot 20 = 200\,\text{V}$ en serie con 20 Ω.
LTK en el lazo, con $i$ de $a$ a $b$ por el resistor de 12 Ω:

$$
40 - 200 = (8 + 12 + 20)\, i
$$

*Solución.*
$i = -160/40 = -4\,\text{A}$, y

$$
v_x = 12\, i = -48\,\text{V}
$$

*Verificación.*
Por análisis nodal en el circuito original, LCK en $a$ y en $b$:

$$
\begin{aligned}
\frac{v_a - 50}{10} + \frac{v_a}{40} + \frac{v_a - v_b}{12} &= 0 \\
\frac{v_b - v_a}{12} + \frac{v_b - 40}{20} &= 8
\end{aligned}
$$

La solución es $v_a = 72\,\text{V}$ y $v_b = 120\,\text{V}$, y $v_x = 72 - 120 = -48\,\text{V}$.
