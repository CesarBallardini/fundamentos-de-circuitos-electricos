*Planteo.*
Los valores de los resistores son conductancias, en siemens; la referencia es la línea inferior.
La fuente de 2 A inyecta corriente en $v_1$ y la de 4 A en $v_3$; de $v_1$ y de $v_3$ bajan 2 S, y de $v_2$ bajan 4 S, con $i_o = 4v_2$ hacia abajo.
Las conductancias de 1 S unen $v_1$ con $v_2$ y $v_2$ con $v_3$; por arriba, entre $v_1$ y $v_3$, están la conductancia de 4 S y la fuente dependiente $i_o$, que lleva corriente de $v_1$ a $v_3$.

*Ecuaciones.*
LCK en los tres nodos, con las corrientes que salen ($i = Gv$):

$$
\begin{aligned}
\text{nodo } v_1\text{:}\quad & 2v_1 + (v_1 - v_2) + 4(v_1 - v_3) + i_o = 2 \\
\text{nodo } v_2\text{:}\quad & (v_2 - v_1) + 4v_2 + (v_2 - v_3) = 0 \\
\text{nodo } v_3\text{:}\quad & 2v_3 + (v_3 - v_2) + 4(v_3 - v_1) = 4 + i_o
\end{aligned}
$$

Con $i_o = 4v_2$:

$$
\begin{bmatrix} 7 & 3 & -4 \\ -1 & 6 & -1 \\ -4 & -5 & 7 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ v_3 \end{bmatrix}
=
\begin{bmatrix} 2 \\ 0 \\ 4 \end{bmatrix}
$$

*Solución.*
De la segunda fila, $v_1 = 6v_2 - v_3$.
La primera y la tercera quedan $45v_2 - 11v_3 = 2$ y $-29v_2 + 11v_3 = 4$; su suma da $16v_2 = 6$:

$$
v_2 = 0.375\,\text{V},
\qquad
v_3 = \frac{45 \cdot 0.375 - 2}{11} = \frac{119}{88} = 1.352\,\text{V},
\qquad
v_1 = 2.25 - 1.3523 = \frac{79}{88} = 0.8977\,\text{V}
$$

con $i_o = 4 \cdot 0.375 = 1.5\,\text{A}$.

*Verificación.*
Balance de potencia.
La fuente de 2 A entrega $2 \cdot 0.89773 = 1.7955\,\text{W}$, la de 4 A, $4 \cdot 1.35227 = 5.4091\,\text{W}$, y la dependiente lleva 1.5 A de 0.89773 V a 1.35227 V y entrega $1.5 \cdot 0.45455 = 0.6818\,\text{W}$: en total, 7.8864 W.
Las conductancias absorben $Gv^2$: $2 \cdot 0.89773^2 + 2 \cdot 1.35227^2 + 4 \cdot 0.375^2 + 0.52273^2 + 0.97727^2 + 4 \cdot 0.45455^2 = 1.6118 + 3.6573 + 0.5625 + 0.2732 + 0.9551 + 0.8264 = 7.8864\,\text{W}$.
