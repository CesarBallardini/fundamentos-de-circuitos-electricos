*Planteo.*
Se llaman $TL$ al conductor de la izquierda (arriba del elemento de $I_1$), $n_2$ y $n_3$ a los dos nodos interiores de la fila del medio (arriba de los elementos de 3 A y de $I_3$), $TR$ al conductor de la derecha (arriba del elemento de 4 A) y $0$ al conductor inferior.
Las corrientes, con el sentido de sus flechas: $I_1$ de $0$ a $TL$; 2 A de $TL$ a $TR$ por arriba; $I_2$ de $n_2$ a $TL$; 7 A de $n_2$ a $n_3$; $I_4$ de $TR$ a $n_3$; 3 A de $n_2$ a $0$; $I_3$ de $n_3$ a $0$; 4 A de $TR$ a $0$.
Se aplica la LCK, corriente que entra igual a corriente que sale, empezando por el nodo con una sola incógnita.

*Ecuaciones.*

$$
\begin{aligned}
\text{nodo } TR\text{:}\quad & 2 = I_4 + 4 \\
\text{nodo } n_3\text{:}\quad & 7 + I_4 = I_3 \\
\text{nodo } n_2\text{:}\quad & 0 = I_2 + 7 + 3 \\
\text{nodo } TL\text{:}\quad & I_1 + I_2 = 2
\end{aligned}
$$

*Solución.*

$$
I_4 = 2 - 4 = -2\,\text{A},
\qquad
I_3 = 7 - 2 = 5\,\text{A},
\qquad
I_2 = -10\,\text{A},
\qquad
I_1 = 2 - I_2 = 12\,\text{A}
$$

Los signos de $I_2$ e $I_4$ indican que esas corrientes circulan en sentido contrario al de sus flechas.

*Verificación.*
La LCK en el conductor inferior, que no se usó: entran $3 + I_3 + 4 = 3 + 5 + 4 = 12\,\text{A}$ y sale $I_1 = 12\,\text{A}$.
