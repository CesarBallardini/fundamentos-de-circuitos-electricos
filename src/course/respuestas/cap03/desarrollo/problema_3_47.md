*Planteo.*
Es el circuito del problema 3.19, resuelto ahora por lazos; las tensiones de nodo $v_1$, $v_2$ y $v_3$ se miden respecto de la línea inferior.
El circuito tiene cinco ventanas, con lazos horarios:

- $i_A$, a la izquierda, entre la fuente de 5 A y el resistor de 4 Ω que baja de $v_1$;
- $i_B$, arriba, entre la fuente de 3 A y el resistor de 2 Ω superior;
- $i_C$, entre el resistor de 2 Ω superior y la fila de los resistores de 8 Ω y 4 Ω;
- $i_D$, con el resistor de 4 Ω de $v_1$, el de 8 Ω y el de 2 Ω que baja de $v_2$;
- $i_E$, con el resistor de 2 Ω de $v_2$, el de 4 Ω y la rama del resistor de 8 Ω con la fuente de 12 V (terminal $+$ arriba).

*Ecuaciones.*
Cada fuente de corriente está en un solo lazo y lo recorre en su sentido: $i_A = 5\,\text{A}$ (la fuente apunta hacia arriba) e $i_B = 3\,\text{A}$ (apunta a la derecha).
LTK en los otros tres lazos, con las caídas en el sentido del lazo:

$$
\begin{aligned}
\text{lazo C:}\quad & 2 (i_C - i_B) + 4 (i_C - i_E) + 8 (i_C - i_D) = 0 \\
\text{lazo D:}\quad & 8 (i_D - i_C) + 2 (i_D - i_E) + 4 (i_D - i_A) = 0 \\
\text{lazo E:}\quad & 4 (i_E - i_C) + 8 i_E + 12 + 2 (i_E - i_D) = 0
\end{aligned}
$$

Con $i_A = 5$ e $i_B = 3$:

$$
\begin{bmatrix} 14 & -8 & -4 \\ -8 & 14 & -2 \\ -4 & -2 & 14 \end{bmatrix}
\begin{bmatrix} i_C \\ i_D \\ i_E \end{bmatrix}
=
\begin{bmatrix} 6 \\ 20 \\ -12 \end{bmatrix}
$$

*Solución.*
El determinante es $\Delta = 1440$, y los de Cramer, $\Delta_C = 2688$, $\Delta_D = 3600$ y $\Delta_E = 48$:

$$
i_C = \frac{28}{15} = 1.8667\,\text{A},
\qquad
i_D = 2.5\,\text{A},
\qquad
i_E = \frac{1}{30} = 0.033333\,\text{A}
$$

Las tensiones de nodo salen de la ley de Ohm en las ramas que bajan a la línea inferior: por el resistor de 4 Ω de $v_1$ bajan $i_A - i_D$, por el de 2 Ω de $v_2$ bajan $i_D - i_E$, y por la rama de $v_3$ baja $i_E$:

$$
v_1 = 4 (5 - 2.5) = 10\,\text{V},
\qquad
v_2 = 2 (2.5 - 0.033333) = 4.933\,\text{V},
\qquad
v_3 = 12 + 8 \cdot 0.033333 = 12.27\,\text{V}
$$

*Verificación.*
El problema 3.19 obtiene las mismas tres tensiones por análisis nodal.
Las ramas horizontales, que no se usaron para hallar las tensiones, también cierran: por el resistor de 8 Ω van de $v_1$ a $v_2$ $i_D - i_C = 0.6333\,\text{A}$, y $8 \cdot 0.6333 = 5.067\,\text{V} = v_1 - v_2$; por el de 2 Ω superior van de $v_1$ a $v_3$ $i_C - i_B = -1.1333\,\text{A}$, y $2 \cdot (-1.1333) = -2.267\,\text{V} = v_1 - v_3$.
