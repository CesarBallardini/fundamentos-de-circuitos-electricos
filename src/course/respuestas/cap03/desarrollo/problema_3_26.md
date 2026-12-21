*Planteo.*
La referencia es la línea inferior.
Entre $v_1$ y $v_3$, por arriba, están la fuente de 3 A, que lleva corriente de $v_1$ a $v_3$, y el resistor de 10 Ω, por el que circula $i_o = (v_1 - v_3)/10$ de $v_1$ a $v_3$.
Los resistores de 5 Ω unen $v_1$ con $v_2$ y $v_2$ con $v_3$.
Cada nodo tiene una rama a tierra: de $v_1$, 20 Ω en serie con la fuente de 15 V (terminal $+$ arriba); de $v_2$, 5 Ω en serie con la fuente dependiente $4i_o$ (terminal $+$ arriba); de $v_3$, 15 Ω en serie con la fuente de 10 V (terminal $-$ arriba).
Como cada fuente de tensión está en serie con un resistor, la corriente de cada rama se escribe directamente: $(v_1 - 15)/20$, $(v_2 - 4i_o)/5$ y $(v_3 + 10)/15$ hacia abajo.

*Ecuaciones.*
LCK en los tres nodos, con las corrientes que salen:

$$
\begin{aligned}
\text{nodo } v_1\text{:}\quad & \frac{v_1 - 15}{20} + \frac{v_1 - v_2}{5} + \frac{v_1 - v_3}{10} + 3 = 0 \\
\text{nodo } v_2\text{:}\quad & \frac{v_2 - v_1}{5} + \frac{v_2 - 4i_o}{5} + \frac{v_2 - v_3}{5} = 0 \\
\text{nodo } v_3\text{:}\quad & \frac{v_3 - v_1}{10} + \frac{v_3 - v_2}{5} + \frac{v_3 + 10}{15} = 3
\end{aligned}
$$

Con $i_o = (v_1 - v_3)/10$ y multiplicadas por 20, 25 y 30:

$$
\begin{bmatrix} 7 & -4 & -2 \\ -7 & 15 & -3 \\ -3 & -6 & 11 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ v_3 \end{bmatrix}
=
\begin{bmatrix} -45 \\ 0 \\ 70 \end{bmatrix}
$$

La matriz no es simétrica, porque la fuente dependiente acopla $v_2$ con $v_1$ y $v_3$.

*Solución.*
La suma de las dos primeras filas da $11v_2 - 5v_3 = -45$; tres veces la primera más siete veces la tercera, $-54v_2 + 71v_3 = 355$.
Con $v_2 = (5v_3 - 45)/11$, la segunda queda $511v_3 = 1475$, y la primera fila da $v_1$:

$$
v_1 = -\frac{525}{73} = -7.192\,\text{V},
\qquad
v_2 = -\frac{1420}{511} = -2.779\,\text{V},
\qquad
v_3 = \frac{1475}{511} = 2.886\,\text{V}
$$

con $i_o = -1.00783\,\text{A}$ y $4i_o = -4.0313\,\text{V}$.

*Verificación.*
Balance de potencia, con las corrientes de rama hacia abajo $(v_1 - 15)/20 = -1.10959\,\text{A}$, $(v_2 - 4i_o)/5 = 0.25049\,\text{A}$ y $(v_3 + 10)/15 = 0.85910\,\text{A}$.
La fuente de 15 V entrega $15 \cdot 1.10959 = 16.644\,\text{W}$; la dependiente, con $-4.0313\,\text{V}$ y 0.25049 A que entran por su terminal $+$, entrega $1.0098\,\text{W}$; la de 10 V, recorrida de $-$ a $+$, entrega $10 \cdot 0.85910 = 8.591\,\text{W}$; la de 3 A lleva su corriente de $-7.1918\,\text{V}$ a $2.8865\,\text{V}$ y entrega $3 \cdot 10.078 = 30.235\,\text{W}$.
En total, 56.479 W; los resistores absorben $24.624 + 0.3137 + 11.071 + 3.8948 + 6.4193 + 10.157 = 56.479\,\text{W}$ (20 Ω, 5 Ω de $v_2$, 15 Ω, 5 Ω entre $v_1$ y $v_2$, 5 Ω entre $v_2$ y $v_3$, 10 Ω).
