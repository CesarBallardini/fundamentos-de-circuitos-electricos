*Planteo.*
Es el circuito de la figura 4.125 (problema 4.59): la fuente de 8 A sube hasta el nodo superior $T$, del que bajan dos ramas hasta la línea inferior, la izquierda con 10 Ω, el terminal $a$ y 50 Ω, y la derecha con 20 Ω, el terminal $b$ y 40 Ω.
El libro pide PSpice; se usa ngspice, con $V_{Th} = v_a - v_b$ a circuito abierto y $R_{Th} = v_{ca}/i_{cc}$.

*Ecuaciones.*
A circuito abierto, las dos ramas de 60 Ω se reparten los 8 A por mitades: $v_a = 4 \cdot 50$ y $v_b = 4 \cdot 40$.
Con $a$ unido a $b$ en un nodo $x$, los de 10 Ω y 20 Ω quedan en paralelo entre $T$ y $x$, y los de 50 Ω y 40 Ω entre $x$ y tierra:

$$
v_x = 8\,(50 \parallel 40),
\qquad
v_T - v_x = 8\,(10 \parallel 20),
\qquad
i_{cc} = \frac{v_T - v_x}{10} - \frac{v_x}{50}
$$

*Solución.*
$v_{ca} = 200 - 160 = 40\,\text{V}$; en cortocircuito, $v_x = 177.778\,\text{V}$, $v_T - v_x = 53.3333\,\text{V}$ e $i_{cc} = 5.33333 - 3.55556 = 1.77778\,\text{A}$:

$$
V_{Th} = 40\,\text{V},
\qquad
R_{Th} = \frac{40}{1.77778} = 22.5\,\Omega
$$

*Verificación con ngspice.*
La copia abierta de la netlist de la caja da $v(a) - v(b) = 200 - 160 = 40\,\text{V}$; la que inyecta 1 A de $b$ hacia $a$ da $212.5 - 150 = 62.5\,\text{V}$, y el aumento, $22.5\,\Omega$, es $R_{Th}$.
