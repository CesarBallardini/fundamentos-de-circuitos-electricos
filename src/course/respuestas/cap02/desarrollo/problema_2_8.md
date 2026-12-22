*Planteo.*
Se llaman $A$ al conductor de la izquierda y de arriba (al que llegan los 8 mA y del que salen los 12 mA y la rama de $i_1$), $N$ al tramo superior del recuadro interior, $P$ al tramo inferior izquierdo, que recibe la rama de $i_2$, y $Q$ al tramo inferior derecho y al conductor de la derecha, que recibe la rama de $i_3$.
Las corrientes, con el sentido de sus flechas: 8 mA de $P$ a $A$, 12 mA de $A$ a $Q$ por el contorno, 9 mA de $Q$ a $P$ por abajo, $i_1$ de $A$ a $N$, $i_2$ de $P$ a $N$ e $i_3$ de $N$ a $Q$.
Se aplica la LCK, corriente que entra igual a corriente que sale, en los nodos que tienen una sola incógnita.

*Ecuaciones.*

$$
\begin{aligned}
\text{nodo } A\text{:}\quad & 8 = 12 + i_1 \\
\text{nodo } Q\text{:}\quad & 12 + i_3 = 9 \\
\text{nodo } N\text{:}\quad & i_1 + i_2 = i_3
\end{aligned}
$$

*Solución.*

$$
i_1 = 8 - 12 = -4\,\text{mA},
\qquad
i_3 = 9 - 12 = -3\,\text{mA},
\qquad
i_2 = i_3 - i_1 = -3 + 4 = 1\,\text{mA}
$$

Los signos negativos indican que $i_1$ circula de $N$ hacia $A$ e $i_3$ de $Q$ hacia $N$.

*Verificación.*
La LCK en el nodo $P$ no se usó: entran 9 mA y salen $8 + i_2 = 8 + 1 = 9\,\text{mA}$, así que se cumple.
