*Planteo.*
El nodo $v_1$ tiene a tierra los resistores de 10 Ω y de 5 Ω; el nodo $v_2$, el resistor de 4 Ω y la fuente de 3 A, que le inyecta corriente desde tierra.
Entre los dos nodos están el resistor de 2 Ω y la fuente de 6 A, que lleva corriente de $v_1$ hacia $v_2$.
Se escribe la LCK en cada nodo con la convención «resistores salen, fuentes entran».

*Ecuaciones.*

$$
\begin{aligned}
\text{nodo } v_1\text{:}\quad & \frac{v_1}{10} + \frac{v_1}{5} + \frac{v_1 - v_2}{2} = -6 \\
\text{nodo } v_2\text{:}\quad & \frac{v_2 - v_1}{2} + \frac{v_2}{4} = 6 + 3
\end{aligned}
$$

En forma matricial, con la regla de la diagonal:

$$
\begin{bmatrix} 0.8 & -0.5 \\ -0.5 & 0.75 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \end{bmatrix}
=
\begin{bmatrix} -6 \\ 9 \end{bmatrix}
$$

*Solución.*
El determinante es $0.8 \cdot 0.75 - 0.5^2 = 0.35$, y por Cramer

$$
v_1 = \frac{(-6)(0.75) - (-0.5)(9)}{0.35} = \frac{-4.5 + 4.5}{0.35} = 0\,\text{V},
\qquad
v_2 = \frac{(0.8)(9) - (-0.5)(-6)}{0.35} = \frac{4.2}{0.35} = 12\,\text{V}
$$

*Verificación.*
Con $v_1 = 0$ los resistores de 10 Ω y de 5 Ω no llevan corriente, y por el de 2 Ω circulan $12/2 = 6\,\text{A}$ de $v_2$ hacia $v_1$: son los 6 A que la fuente devuelve a $v_2$.
En $v_2$ entran $6 + 3 = 9\,\text{A}$ por las fuentes y salen $6 + 12/4 = 9\,\text{A}$ por los resistores.
Balance de potencia: la fuente de 3 A entrega $3 \cdot 12 = 36\,\text{W}$ y la de 6 A, que eleva su corriente de 0 V a 12 V, entrega $6 \cdot 12 = 72\,\text{W}$; los resistores de 2 Ω y de 4 Ω absorben $12^2/2 + 12^2/4 = 72 + 36 = 108\,\text{W}$, lo mismo que entregan las fuentes.
