*Planteo.*
Con la línea inferior como referencia, el circuito tiene dos nodos superiores: $A$ a la izquierda y $B$ a la derecha.
En $A$ están la fuente de 4 A, que inyecta corriente, y los resistores de 5 Ω ($I_1$) y de 10 Ω ($I_2$) hacia abajo.
En $B$ están los resistores de 10 Ω ($I_3$) y de 5 Ω ($I_4$) hacia abajo y la fuente de 5 A, que inyecta corriente.
La fuente de 2 A une $A$ con $B$ y lleva su corriente de $B$ hacia $A$.
Como la corriente de esa rama es conocida, los dos nodos no se acoplan por ninguna tensión y cada LCK se resuelve por separado.

*Ecuaciones.*

$$
\begin{aligned}
\text{nodo } A\text{:}\quad & \frac{v_A}{5} + \frac{v_A}{10} = 4 + 2 \\
\text{nodo } B\text{:}\quad & \frac{v_B}{10} + \frac{v_B}{5} = 5 - 2
\end{aligned}
$$

*Solución.*
Las dos ecuaciones tienen la misma conductancia, $1/5 + 1/10 = 0.3\,\text{S}$:

$$
v_A = \frac{6}{0.3} = 20\,\text{V},
\qquad
v_B = \frac{3}{0.3} = 10\,\text{V}
$$

y por la ley de Ohm

$$
I_1 = \frac{20}{5} = 4\,\text{A},
\qquad
I_2 = \frac{20}{10} = 2\,\text{A},
\qquad
I_3 = \frac{10}{10} = 1\,\text{A},
\qquad
I_4 = \frac{10}{5} = 2\,\text{A}
$$

*Verificación.*
La LCK en la línea inferior: suben $4 + 5 = 9\,\text{A}$ por las fuentes y bajan $4 + 2 + 1 + 2 = 9\,\text{A}$ por los resistores.
Balance de potencia: la fuente de 4 A entrega $4 \cdot 20 = 80\,\text{W}$, la de 5 A entrega $5 \cdot 10 = 50\,\text{W}$, y la de 2 A, que lleva su corriente de 10 V a 20 V, entrega $2 \cdot (20 - 10) = 20\,\text{W}$.
Los resistores absorben $5 \cdot 4^2 + 10 \cdot 2^2 + 10 \cdot 1^2 + 5 \cdot 2^2 = 80 + 40 + 10 + 20 = 150\,\text{W}$, lo mismo que entregan las fuentes.
