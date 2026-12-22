*Planteo.*
El circuito tiene dos mallas que comparten el elemento central de 5 V, con el $+$ arriba.
La malla izquierda tiene además el elemento $V_1$ (con el $+$ arriba) y, en el conductor superior, el de 1 V (con el $+$ a la izquierda); la derecha, el de 2 V en el conductor superior (con el $+$ a la izquierda) y el elemento $V_2$ (con el $+$ arriba).
Se recorre cada malla en sentido horario y se suman las tensiones con el signo del primer terminal que se encuentra: una caída ($+$ a $-$) suma, una subida resta.

*Ecuaciones.*

$$
\begin{aligned}
\text{malla izquierda:}\quad & -V_1 + 1 + 5 = 0 \\
\text{malla derecha:}\quad & -5 + 2 + V_2 = 0
\end{aligned}
$$

*Solución.*

$$
V_1 = 1 + 5 = 6\,\text{V},
\qquad
V_2 = 5 - 2 = 3\,\text{V}
$$

*Verificación.*
El lazo exterior, que no se usó, recorre $V_1$, 1 V, 2 V y $V_2$: $-V_1 + 1 + 2 + V_2 = -6 + 1 + 2 + 3 = 0$, y la LTK se cumple.
