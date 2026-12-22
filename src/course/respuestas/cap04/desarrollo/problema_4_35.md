*Planteo.*
Es el circuito del problema 4.12: la fuente de 12 V con el resistor de 6 Ω alimenta el nodo $B$, del que baja el de 3 Ω; la de 19 V con el de 4 Ω alimenta el nodo $C$, del que baja el de 12 Ω; la fuente de 2 A lleva su corriente de $C$ a $B$.
Se retira el resistor de 5 Ω, sobre el que está $v_o$ con el $+$ en $B$, y se calcula el equivalente de Thevenin entre $B$ y $C$; $V_{Th} = v_B - v_C$ a circuito abierto.

*Ecuaciones.*
Sin el resistor de 5 Ω, la LCK en $B$ (entran los 2 A) y en $C$ (salen los 2 A) queda desacoplada:

$$
\frac{v_B - 12}{6} + \frac{v_B}{3} = 2,
\qquad
\frac{v_C - 19}{4} + \frac{v_C}{12} = -2
$$

Con las fuentes apagadas, $B$ ve a tierra $6 \parallel 3$ y $C$ ve $12 \parallel 4$, en serie entre $B$ y $C$:

$$
R_{Th} = 6 \parallel 3 + 12 \parallel 4
$$

*Solución.*
$0.5\, v_B = 4$, así que $v_B = 8\,\text{V}$; $v_C/3 = 2.75$, así que $v_C = 8.25\,\text{V}$.

$$
V_{Th} = 8 - 8.25 = -0.25\,\text{V},
\qquad
R_{Th} = 2 + 3 = 5\,\Omega
$$

Con el resistor de 5 Ω de vuelta, el divisor de tensión da

$$
v_o = -0.25 \cdot \frac{5}{5 + 5} = -0.125\,\text{V}
$$

*Verificación.*
El análisis nodal del problema 4.12, con el resistor de 5 Ω presente y sin equivalentes, da $v_B = 8.05\,\text{V}$ y $v_C = 8.175\,\text{V}$, cuya diferencia es el mismo $v_o = -0.125\,\text{V}$; la superposición de aquel problema también dio ese valor.
La corriente del resistor de 5 Ω que da el equivalente, $-0.25/(5 + 5) = -0.025\,\text{A}$, cumple la LCK en $B$ con aquellas tensiones: $(8.05 - 12)/6 + 8.05/3 - 0.025 = -0.65833 + 2.68333 - 0.025 = 2\,\text{A}$, la que inyecta la fuente de 2 A.
