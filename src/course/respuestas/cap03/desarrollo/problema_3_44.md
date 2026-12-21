*Planteo.*
El lazo $i_1$ (arriba a la izquierda) pasa por el resistor de 2 Ω, la fuente de 6 V del borde superior (terminal $+$ a la izquierda), el resistor de 4 Ω vertical y el de 1 Ω horizontal.
El lazo $i_2$ (abajo a la izquierda) pasa por el resistor de 5 Ω, el de 1 Ω y la fuente de 3 A, que apunta hacia arriba.
El lazo $i_3$ (derecha) pasa por el resistor de 4 Ω, la fuente de 3 A y la fuente de 12 V (terminal $+$ arriba) del borde derecho.
Los tres giran en sentido horario; por el resistor de 1 Ω $i_2$ va hacia la derecha e $i_1$ hacia la izquierda, así que $i_o = i_2 - i_1$.

*Ecuaciones.*
La fuente de 3 A es compartida: $i_2$ la recorre hacia abajo e $i_3$ hacia arriba, así que $i_3 - i_2 = 3$, y los lazos 2 y 3 forman un superlazo.
LTK en el lazo 1 y en el superlazo (5 Ω, 1 Ω, 4 Ω y 12 V), con las caídas en el sentido del lazo:

$$
\begin{aligned}
\text{lazo 1:}\quad & 2 i_1 + 6 + 4 (i_1 - i_3) + 1 \cdot (i_1 - i_2) = 0 \\
\text{superlazo:}\quad & 5 i_2 + 1 \cdot (i_2 - i_1) + 4 (i_3 - i_1) + 12 = 0
\end{aligned}
$$

es decir $7 i_1 - i_2 - 4 i_3 = -6$ y $-5 i_1 + 6 i_2 + 4 i_3 = -12$.

*Solución.*
Con $i_3 = i_2 + 3$, el lazo 1 queda $7 i_1 - 5 i_2 = 6$ y el superlazo $-5 i_1 + 10 i_2 = -24$, es decir $i_1 = 2 i_2 + 4.8$.
Al reemplazar: $14 i_2 + 33.6 - 5 i_2 = 6$, de donde $9 i_2 = -27.6$:

$$
i_2 = -\frac{46}{15} = -3.0667\,\text{A},
\qquad
i_1 = -\frac{4}{3} = -1.3333\,\text{A},
\qquad
i_3 = -\frac{1}{15} = -0.06667\,\text{A}
$$

$$
i_o = i_2 - i_1 = -\frac{46}{15} + \frac{20}{15} = -\frac{26}{15} = -1.733\,\text{A}
$$

*Verificación.*
Por análisis nodal, con la línea inferior como referencia: la fuente de 12 V fija en 12 V el nodo superior derecho, y la de 6 V pone la esquina superior izquierda en $12 + 6 = 18\,\text{V}$.
Quedan $v_L$, entre los resistores de 2 Ω, 5 Ω y 1 Ω, y $v_C$, entre el de 1 Ω, el de 4 Ω y la fuente de 3 A:

$$
\begin{aligned}
& \frac{v_L - 18}{2} + \frac{v_L}{5} + \frac{v_L - v_C}{1} = 0
&&\Rightarrow\quad 1.7\,v_L - v_C = 9 \\
& \frac{v_C - v_L}{1} + \frac{v_C - 12}{4} = 3
&&\Rightarrow\quad -v_L + 1.25\,v_C = 6
\end{aligned}
$$

El determinante es $1.7 \cdot 1.25 - 1 = 1.125$, y $v_L = (9 \cdot 1.25 + 6)/1.125 = 15.333\,\text{V}$, $v_C = (1.7 \cdot 6 + 9)/1.125 = 17.067\,\text{V}$.
Por el resistor de 1 Ω circulan hacia la derecha $i_o = v_L - v_C = -1.733\,\text{A}$, como por lazos.
