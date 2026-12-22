*Planteo.*
La red tiene tres nodos, el de arriba $T$, el de la izquierda $L$ y el de la derecha $R$, unidos por cinco ramas: dos entre $L$ y $T$, dos entre $T$ y $R$ y una entre $L$ y $R$.
Las corrientes, con el sentido de sus flechas: 4 A de $L$ a $T$ por el arco exterior izquierdo, $i_1$ de $T$ a $L$ por el interior, $i_2$ de $T$ a $R$ por el arco interior derecho, $-2$ A de $R$ a $T$ por el exterior, y 3 A de $L$ a $R$ por abajo.
Con tres nodos hay dos ecuaciones de LCK independientes.

*Ecuaciones.*
Corriente que entra igual a corriente que sale:

$$
\begin{aligned}
\text{nodo } L\text{:}\quad & i_1 = 4 + 3 \\
\text{nodo } R\text{:}\quad & 3 + i_2 = -2
\end{aligned}
$$

*Solución.*

$$
i_1 = 7\,\text{A},
\qquad
i_2 = -2 - 3 = -5\,\text{A}
$$

El signo de $i_2$ indica que por el arco interior derecho circulan 5 A de $R$ hacia $T$.

*Verificación.*
La LCK en $T$, que no se usó: entran $4 + (-2) = 2\,\text{A}$ y salen $i_1 + i_2 = 7 - 5 = 2\,\text{A}$.
