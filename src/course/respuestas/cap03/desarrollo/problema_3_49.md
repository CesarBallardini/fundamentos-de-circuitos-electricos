*Planteo.*
El lazo $i_1$ (abajo a la izquierda) pasa por el resistor de 2 Ω izquierdo, por el que $i_o$ baja, el de 1 Ω y la fuente dependiente $2i_o$, que lleva corriente de tierra hacia el nodo $v_o$.
El lazo $i_2$ (abajo a la derecha) pasa por la fuente dependiente, el resistor de 2 Ω de la fila media y la fuente de 16 V (terminal $+$ arriba).
El lazo $i_3$ (arriba) pasa por el resistor de 3 Ω y, por debajo, por los de 2 Ω y 1 Ω de la fila media.
Los tres giran en sentido horario; $i_1$ sube por el resistor de 2 Ω izquierdo, así que $i_o = -i_1$.

*Ecuaciones.*
Por la fuente dependiente $i_1$ baja e $i_2$ sube: $i_2 - i_1 = 2 i_o = -2 i_1$, es decir $i_2 = -i_1$, y los lazos 1 y 2 forman un superlazo.
LTK en el superlazo (2 Ω izquierdo, 1 Ω, 2 Ω de la fila media y 16 V) y en el lazo 3, con las caídas en el sentido del lazo:

$$
\begin{aligned}
\text{superlazo:}\quad & 2 i_1 + 1 \cdot (i_1 - i_3) + 2 (i_2 - i_3) + 16 = 0 \\
\text{lazo 3:}\quad & 3 i_3 + 2 (i_3 - i_2) + 1 \cdot (i_3 - i_1) = 0
\end{aligned}
$$

*Solución.*
Con $i_2 = -i_1$, el superlazo queda $i_1 - 3 i_3 = -16$ y el lazo 3, $i_1 + 6 i_3 = 0$, es decir $i_1 = -6 i_3$.
Al reemplazar: $-9 i_3 = -16$:

$$
i_3 = \frac{16}{9} = 1.7778\,\text{A},
\qquad
i_1 = -\frac{32}{3}\,\text{A},
\qquad
i_2 = \frac{32}{3}\,\text{A}
$$

$$
i_o = -i_1 = \frac{32}{3} = 10.67\,\text{A}
$$

Por el resistor de 2 Ω de la fila media circulan $i_2 - i_3 = 80/9\,\text{A}$ de $v_o$ hacia la fuente de 16 V:

$$
v_o = 16 + 2 \cdot \frac{80}{9} = \frac{304}{9} = 33.78\,\text{V}
$$

*Verificación.*
Por análisis nodal, con la línea inferior como referencia: la fuente fija en 16 V el nodo derecho, y quedan $v_L$ (nodo izquierdo, con $i_o = v_L/2$) y $v_o$.
LCK en cada nodo; la fuente dependiente entrega $2 i_o = v_L$ a $v_o$:

$$
\begin{aligned}
& \frac{v_L}{2} + \frac{v_L - v_o}{1} + \frac{v_L - 16}{3} = 0
&&\Rightarrow\quad 11 v_L - 6 v_o = 32 \\
& \frac{v_o - v_L}{1} + \frac{v_o - 16}{2} = v_L
&&\Rightarrow\quad -4 v_L + 3 v_o = 16
\end{aligned}
$$

La segunda da $v_o = (16 + 4 v_L)/3$; en la primera, $11 v_L - 32 - 8 v_L = 32$, así que $v_L = 64/3\,\text{V}$, $v_o = 304/9 = 33.78\,\text{V}$ e $i_o = v_L/2 = 10.67\,\text{A}$.
