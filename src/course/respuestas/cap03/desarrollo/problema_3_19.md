*Planteo.*
La referencia es la línea inferior.
La fuente de 5 A inyecta corriente en $v_1$, del que bajan 4 Ω; el resistor de 8 Ω une $v_1$ con $v_2$, del que bajan 2 Ω, y el de 4 Ω une $v_2$ con $v_3$.
Por arriba, entre $v_1$ y $v_3$, están el resistor de 2 Ω y la fuente de 3 A, que lleva corriente de $v_1$ a $v_3$.
De $v_3$ baja el resistor de 8 Ω en serie con la fuente de 12 V (terminal $+$ arriba): esa rama lleva hacia abajo $(v_3 - 12)/8$.

*Ecuaciones.*
LCK en los tres nodos, con las corrientes que salen:

$$
\begin{aligned}
\text{nodo } v_1\text{:}\quad & \frac{v_1}{4} + \frac{v_1 - v_2}{8} + \frac{v_1 - v_3}{2} + 3 = 5 \\
\text{nodo } v_2\text{:}\quad & \frac{v_2 - v_1}{8} + \frac{v_2}{2} + \frac{v_2 - v_3}{4} = 0 \\
\text{nodo } v_3\text{:}\quad & \frac{v_3 - v_1}{2} + \frac{v_3 - v_2}{4} + \frac{v_3 - 12}{8} = 3
\end{aligned}
$$

Multiplicadas por 8:

$$
\begin{bmatrix} 7 & -1 & -4 \\ -1 & 7 & -2 \\ -4 & -2 & 7 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ v_3 \end{bmatrix}
=
\begin{bmatrix} 16 \\ 0 \\ 36 \end{bmatrix}
$$

*Solución.*
De la segunda fila, $v_1 = 7v_2 - 2v_3$.
Al reemplazar en las otras dos: $48v_2 - 18v_3 = 16$ y $-30v_2 + 15v_3 = 36$, es decir $v_3 = 2.4 + 2v_2$.
Entonces $48v_2 - 43.2 - 36v_2 = 16$, $12v_2 = 59.2$:

$$
v_2 = \frac{74}{15} = 4.933\,\text{V},
\qquad
v_3 = \frac{184}{15} = 12.27\,\text{V},
\qquad
v_1 = 7 \cdot 4.9333 - 2 \cdot 12.267 = 10\,\text{V}
$$

*Verificación.*
Balance de potencia.
La fuente de 5 A entrega $5 \cdot 10 = 50\,\text{W}$; la de 3 A lleva su corriente de 10 V a 12.267 V y entrega $3 \cdot 2.2667 = 6.8\,\text{W}$; por la fuente de 12 V bajan $(12.267 - 12)/8 = 0.03333\,\text{A}$, que entran por su terminal $+$, así que absorbe $12 \cdot 0.03333 = 0.4\,\text{W}$.
La potencia neta de las fuentes es $50 + 6.8 - 0.4 = 56.4\,\text{W}$.
Los resistores absorben $25 + 3.2089 + 12.169 + 13.444 + 2.5689 + 0.0089 = 56.4\,\text{W}$ (4 Ω y 8 Ω de $v_1$, 2 Ω de $v_2$, 4 Ω entre $v_2$ y $v_3$, 2 Ω superior y 8 Ω de $v_3$).
