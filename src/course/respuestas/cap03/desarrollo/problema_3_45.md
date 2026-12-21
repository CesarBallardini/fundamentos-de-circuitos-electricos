*Planteo.*
El circuito es una grilla de cuatro ventanas con lazos horarios: $i_1$ arriba a la izquierda (resistor de 4 Ω, fuente de 4 A y resistor de 2 Ω), $i_2$ arriba a la derecha (resistor de 8 Ω, lateral derecho, resistor de 6 Ω y fuente de 4 A), $i_3$ abajo a la izquierda (fuente de 30 V con el terminal $+$ arriba, resistor de 2 Ω y resistor de 3 Ω) e $i_4$ abajo a la derecha (resistores de 6 Ω, 1 Ω y 3 Ω).
La fuente de 4 A, en la rama vertical superior, apunta hacia arriba.
La corriente pedida sube por la fuente de 30 V, que sólo pertenece al lazo 3: $i = i_3$.

*Ecuaciones.*
Por la fuente de 4 A, $i_1$ baja e $i_2$ sube: $i_2 - i_1 = 4$, y los lazos 1 y 2 forman un superlazo.
LTK en el superlazo (4 Ω, 8 Ω, 6 Ω y 2 Ω) y en los lazos 3 y 4, con las caídas en el sentido del lazo:

$$
\begin{aligned}
\text{superlazo:}\quad & 4 i_1 + 8 i_2 + 6 (i_2 - i_4) + 2 (i_1 - i_3) = 0 \\
\text{lazo 3:}\quad & -30 + 2 (i_3 - i_1) + 3 (i_3 - i_4) = 0 \\
\text{lazo 4:}\quad & 6 (i_4 - i_2) + 1 \cdot i_4 + 3 (i_4 - i_3) = 0
\end{aligned}
$$

*Solución.*
Con $i_2 = i_1 + 4$ quedan tres incógnitas:

$$
\begin{bmatrix} 20 & -2 & -6 \\ -2 & 5 & -3 \\ -6 & -3 & 10 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_3 \\ i_4 \end{bmatrix}
=
\begin{bmatrix} -56 \\ 30 \\ 24 \end{bmatrix}
$$

El determinante es $\Delta = 20 \cdot 41 + 2 \cdot (-38) - 6 \cdot 36 = 820 - 76 - 216 = 528$.
Con la columna de $i_3$ reemplazada por el vector de fuentes:

$$
\Delta_3 =
\begin{vmatrix} 20 & -56 & -6 \\ -2 & 30 & -3 \\ -6 & 24 & 10 \end{vmatrix}
= 7440 - 2128 - 792 = 4520
$$

$$
i = i_3 = \frac{4520}{528} = \frac{565}{66} = 8.561\,\text{A}
$$

Las otras corrientes de lazo son $i_1 = -0.5530\,\text{A}$, $i_2 = 3.4470\,\text{A}$ e $i_4 = 51/11 = 4.6364\,\text{A}$.

*Verificación.*
Por análisis nodal, con la línea inferior como referencia: la fuente fija en 30 V el nodo izquierdo; las incógnitas son $v_T$ (arriba, entre el 4 Ω, el 8 Ω y la fuente de 4 A), $v_M$ (centro) y $v_R$ (derecha, con el lateral).
La fuente de 4 A saca corriente de $v_M$ y la entrega a $v_T$:

$$
\begin{aligned}
& \frac{v_T - 30}{4} + \frac{v_T - v_R}{8} = 4 \\
& \frac{v_M - 30}{2} + \frac{v_M}{3} + \frac{v_M - v_R}{6} = -4 \\
& \frac{v_R - v_T}{8} + \frac{v_R - v_M}{6} + \frac{v_R}{1} = 0
\end{aligned}
$$

La solución es $v_T = 32.212\,\text{V}$, $v_M = 11.773\,\text{V}$ y $v_R = 4.6364\,\text{V}$ (la caída en el resistor de 1 Ω, que coincide con $1 \cdot i_4$).
La corriente que sale del nodo de 30 V por los resistores de 4 Ω y 2 Ω, y que sube por la fuente, es

$$
i = \frac{30 - 32.212}{4} + \frac{30 - 11.773}{2} = -0.5530 + 9.1136 = 8.561\,\text{A}
$$
