*Planteo.*
Además de $A$, $B$ y $C$, se llaman $TL$ y $TR$ a las esquinas superiores izquierda y derecha y $BL$ a la inferior izquierda.
Las corrientes, con el sentido de sus flechas:

- 8 A de $TR$ a $TL$ por el conductor superior, y 4 A de $C$ a $BL$ por el inferior;
- 2 A de $A$ a $TL$ y $i_1$ de $BL$ a $A$, por el lado izquierdo del rectángulo;
- 12 A de $A$ a $B$ por el conductor del medio;
- $i_2$ de $B$ a $TR$ y 14 A de $B$ a $C$, por el lado derecho;
- 10 A de $TL$ a $BL$ por el arco de la izquierda, e $i_3$ de $C$ a $TR$ por el de la derecha.

Se aplica la LCK, corriente que entra igual a corriente que sale, en los nodos con una sola incógnita.

*Ecuaciones.*

$$
\begin{aligned}
\text{nodo } A\text{:}\quad & i_1 = 2 + 12 \\
\text{nodo } B\text{:}\quad & 12 = i_2 + 14 \\
\text{nodo } TR\text{:}\quad & i_2 + i_3 = 8
\end{aligned}
$$

*Solución.*

$$
i_1 = 14\,\text{A},
\qquad
i_2 = 12 - 14 = -2\,\text{A},
\qquad
i_3 = 8 - i_2 = 8 + 2 = 10\,\text{A}
$$

El signo de $i_2$ indica que por el tramo superior derecho circulan 2 A de $TR$ hacia $B$.

*Verificación.*
Los tres nodos que no se usaron cumplen la LCK:
en $TL$ entran $8 + 2 = 10\,\text{A}$ y salen los 10 A del arco;
en $BL$ entran $10 + 4 = 14\,\text{A}$ y sale $i_1 = 14\,\text{A}$;
en $C$ entran 14 A y salen $4 + i_3 = 14\,\text{A}$.
