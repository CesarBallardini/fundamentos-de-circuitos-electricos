*Planteo.*
Es el circuito del ejemplo 3.4 (figura 3.12), que se describe a ngspice con una línea por elemento; los nodos 1 a 4 son los de la figura y la línea inferior es el nodo 0.
La fuente de 20 V va del nodo 1 ($+$) al 2 ($-$) y la fuente de 10 A entra al nodo 2 desde tierra.
Bajan a tierra el resistor de 2 Ω desde el nodo 1, el de 4 Ω desde el 3 y el de 1 Ω desde el 4; el de 6 Ω une los nodos 2 y 3, y el de 3 Ω, por arriba, los nodos 1 y 4, con $v_x = v_1 - v_4$.
La fuente dependiente $3v_x$ tiene el $+$ en el nodo 3 y el $-$ en el 4: en ngspice es una fuente de tensión controlada por tensión, `Evx 3 4 1 4 3`.

*Ecuaciones.*
Las dos fuentes de tensión forman los supernodos 1–2 y 3–4; con las corrientes que salen de cada uno:

$$
\begin{aligned}
1\text{–}2\text{:}\quad & \frac{v_1}{2} + \frac{v_1 - v_4}{3} + \frac{v_2 - v_3}{6} = 10 \\
3\text{–}4\text{:}\quad & \frac{v_3 - v_2}{6} + \frac{v_3}{4} + \frac{v_4}{1} + \frac{v_4 - v_1}{3} = 0 \\
\text{fuentes:}\quad & v_2 = v_1 - 20, \qquad v_3 = v_4 + 3(v_1 - v_4) = 3v_1 - 2v_4
\end{aligned}
$$

*Solución.*
En el supernodo 1–2, multiplicado por 6, los términos en $v_4$ se anulan: $3v_1 + 2(v_1 - v_4) + (v_1 - 20 - 3v_1 + 2v_4) = 60$, es decir $3v_1 = 80$.
En el 3–4, multiplicado por 12, queda $9v_1 + 6v_4 + 40 = 0$.
Entonces

$$
v_1 = \frac{80}{3} = 26.67\,\text{V},
\quad
v_2 = \frac{20}{3} = 6.667\,\text{V},
\quad
v_3 = \frac{520}{3} = 173.3\,\text{V},
\quad
v_4 = -\frac{140}{3} = -46.67\,\text{V}
$$

ngspice informa los mismos valores, que son también los del ejemplo 3.4.

*Verificación.*
$v_x = v_1 - v_4 = 73.33\,\text{V}$ y $v_3 - v_4 = 220\,\text{V} = 3v_x$.
Corrientes de rama: 13.333 A bajan por el resistor de 2 Ω, 24.444 A van del nodo 1 al 4 por el de 3 Ω, 27.778 A del nodo 3 al 2 por el de 6 Ω, 43.333 A bajan por el de 4 Ω y 46.667 A suben por el de 1 Ω.
Balance de potencia: la fuente de 20 V lleva $13.333 + 24.444 = 37.778\,\text{A}$ del nodo 2 al 1 y entrega 755.56 W; la de 10 A entrega $10 \cdot 6.667 = 66.67\,\text{W}$; la dependiente lleva $27.778 + 43.333 = 71.111\,\text{A}$ del nodo 4 al 3 y entrega $220 \cdot 71.111 = 15644.44\,\text{W}$.
Los resistores absorben $355.56 + 1792.59 + 4629.63 + 7511.11 + 2177.78 = 16466.67\,\text{W}$, la suma de lo que entregan las tres fuentes.
