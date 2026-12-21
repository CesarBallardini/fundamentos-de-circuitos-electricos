*Planteo.*
Es el circuito del problema 3.14, resuelto ahora por lazos.
El lazo $i_1$ (arriba) pasa por la fuente de 5 A, que apunta a la derecha, y por el resistor de 2 Ω.
El lazo $i_2$ (abajo a la izquierda) pasa por la fuente de 40 V (terminal $+$ arriba), el resistor de 1 Ω, el de 2 Ω y el de 4 Ω, sobre el que se mide $v_o$.
El lazo $i_3$ (abajo a la derecha) pasa por el resistor de 4 Ω, el de 8 Ω y la fuente de 20 V (terminal $-$ arriba).
Los tres giran en sentido horario; por el resistor de 4 Ω $i_2$ baja e $i_3$ sube, así que $v_o = 4 (i_2 - i_3)$.

*Ecuaciones.*
La fuente de 5 A sólo está en el lazo 1 y lo recorre en su sentido: $i_1 = 5\,\text{A}$.
LTK en los lazos 2 y 3, con las caídas en el sentido del lazo; $i_3$ baja por la fuente de 20 V de $-$ a $+$:

$$
\begin{aligned}
\text{lazo 2:}\quad & -40 + 1 \cdot i_2 + 2 (i_2 - i_1) + 4 (i_2 - i_3) = 0 \\
\text{lazo 3:}\quad & 4 (i_3 - i_2) + 8 i_3 - 20 = 0
\end{aligned}
$$

Con $i_1 = 5$:

$$
\begin{bmatrix} 7 & -4 \\ -4 & 12 \end{bmatrix}
\begin{bmatrix} i_2 \\ i_3 \end{bmatrix}
=
\begin{bmatrix} 50 \\ 20 \end{bmatrix}
$$

*Solución.*
El determinante es $7 \cdot 12 - 4^2 = 68$, y por Cramer

$$
i_2 = \frac{50 \cdot 12 + 4 \cdot 20}{68} = \frac{680}{68} = 10\,\text{A},
\qquad
i_3 = \frac{7 \cdot 20 + 4 \cdot 50}{68} = \frac{340}{68} = 5\,\text{A}
$$

$$
v_o = 4 (10 - 5) = 20\,\text{V}
$$

*Verificación.*
El problema 3.14 obtiene el mismo $v_o = 20\,\text{V}$ por análisis nodal.
Las otras dos ramas que llegan al nodo $v_o$ dan la misma tensión: por la izquierda, $40 - 1 \cdot 10 - 2 (10 - 5) = 20\,\text{V}$; por la derecha, el terminal $-$ de la fuente está a $-20\,\text{V}$ y el resistor de 8 Ω suma $8 \cdot 5 = 40\,\text{V}$, $-20 + 40 = 20\,\text{V}$.
