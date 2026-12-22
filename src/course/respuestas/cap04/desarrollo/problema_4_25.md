*Planteo.*
Los cruces de conductores sin salto son uniones, así que el circuito tiene cuatro nodos: $TL$ y $TR$ arriba, $BL$ abajo a la izquierda y $BR$ abajo a la derecha.
Entre $TL$ y $BL$ están la fuente de 3 A (con la flecha hacia $BL$) y el resistor de 4 Ω; entre $TL$ y $TR$, la fuente de 2 A (con la flecha hacia $TR$) y el resistor de 9 Ω; entre $TR$ y $BR$, la fuente de 6 A (con la flecha hacia $BR$) y el resistor de 5 Ω.
Entre $BL$ y $BR$ están en serie el resistor de 2 Ω, con $v_o$ y el $+$ en $BL$, y la fuente de 30 V, con el $-$ en $BR$; se llama $x$ al nodo entre los dos.
Cada fuente de corriente con su resistor en paralelo pasa a una fuente de tensión en serie, y queda un único lazo.

*Ecuaciones.*
La fuente de tensión equivalente vale $IR$ y tiene el $+$ en el nodo al que entra la corriente:
2 A con 9 Ω dan 18 V con el $+$ en $TR$; 6 A con 5 Ω, 30 V con el $+$ en $BR$; 3 A con 4 Ω, 12 V con el $+$ en $BL$.
Con $i$ en el sentido $TL \to TR \to BR \to x \to BL \to TL$, la LTK suma las caídas en ese sentido:

$$
(9i - 18) + (5i - 30) - 30 + 2i + (4i + 12) = 0
$$

*Solución.*
$20\,i = 66$, así que $i = 3.3\,\text{A}$.
La corriente recorre el resistor de 2 Ω de $x$ a $BL$, es decir del $-$ al $+$ de $v_o$:

$$
v_o = -2 \cdot 3.3 = -6.6\,\text{V}
$$

*Verificación.*
Por análisis nodal en el circuito original, con $BR$ como referencia y $v_x = 30\,\text{V}$, la LCK en $TL$, $TR$ y $BL$ es

$$
\begin{aligned}
3 + 2 + \frac{v_{TL} - v_{BL}}{4} + \frac{v_{TL} - v_{TR}}{9} &= 0 \\
-2 + 6 + \frac{v_{TR} - v_{TL}}{9} + \frac{v_{TR}}{5} &= 0 \\
-3 + \frac{v_{BL} - v_{TL}}{4} + \frac{v_{BL} - 30}{2} &= 0
\end{aligned}
$$

La solución es $v_{TL} = -1.8\,\text{V}$, $v_{TR} = -13.5\,\text{V}$ y $v_{BL} = 23.4\,\text{V}$, y $v_o = v_{BL} - v_x = 23.4 - 30 = -6.6\,\text{V}$.
