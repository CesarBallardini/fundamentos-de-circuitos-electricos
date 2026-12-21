*Planteo.*
Todos los resistores son de 2 Ω.
La fuente de 12 V (terminal $+$ arriba) alimenta el nodo izquierdo $L$, que se une por el resistor superior, con $v_1$ ($+$ a la izquierda), al nodo derecho $R$, y por el resistor izquierdo de la fila media al nodo central $M$.
De $M$ bajan un resistor a tierra y otro va a $R$; de $R$ baja el resistor sobre el que se mide $v_2$ ($+$ arriba).
Los lazos giran en sentido horario: $i_1$ abajo a la izquierda (fuente, resistor $L$–$M$ y resistor de $M$ a tierra), $i_2$ abajo a la derecha (resistor de $M$ a tierra, resistor $M$–$R$ y resistor de $v_2$) e $i_3$ arriba (resistor superior, resistor $M$–$R$ y resistor $L$–$M$).
El resistor superior sólo lleva $i_3$, hacia la derecha, y el de $v_2$ sólo $i_2$, hacia abajo: $v_1 = 2 i_3$ y $v_2 = 2 i_2$.

*Ecuaciones.*
LTK en cada lazo, con las caídas en el sentido del lazo:

$$
\begin{aligned}
\text{lazo 1:}\quad & -12 + 2 (i_1 - i_3) + 2 (i_1 - i_2) = 0 \\
\text{lazo 2:}\quad & 2 (i_2 - i_1) + 2 (i_2 - i_3) + 2 i_2 = 0 \\
\text{lazo 3:}\quad & 2 i_3 + 2 (i_3 - i_2) + 2 (i_3 - i_1) = 0
\end{aligned}
$$

es decir

$$
\begin{bmatrix} 4 & -2 & -2 \\ -2 & 6 & -2 \\ -2 & -2 & 6 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \end{bmatrix}
=
\begin{bmatrix} 12 \\ 0 \\ 0 \end{bmatrix}
$$

*Solución.*
La resta de los lazos 2 y 3 da $8 i_2 - 8 i_3 = 0$, es decir $i_2 = i_3$; el lazo 2 queda $-2 i_1 + 4 i_2 = 0$, es decir $i_1 = 2 i_2$, y el lazo 1, $8 i_2 - 4 i_2 = 12$:

$$
i_1 = 6\,\text{A},
\qquad
i_2 = i_3 = 3\,\text{A}
$$

$$
v_1 = 2 \cdot 3 = 6\,\text{V},
\qquad
v_2 = 2 \cdot 3 = 6\,\text{V}
$$

*Verificación.*
Por análisis nodal, con la línea inferior como referencia y $v_L = 12\,\text{V}$, la LCK en $M$ y en $R$, multiplicada por 2, da

$$
3 v_M - v_R = 12,
\qquad
-v_M + 3 v_R = 12
$$

Las dos ecuaciones son simétricas, así que $v_M = v_R$ y $2 v_M = 12$: $v_M = v_R = 6\,\text{V}$.
Entonces $v_1 = v_L - v_R = 6\,\text{V}$ y $v_2 = v_R = 6\,\text{V}$; además, el resistor entre $M$ y $R$ no tiene tensión, como indica $i_2 - i_3 = 0$.
