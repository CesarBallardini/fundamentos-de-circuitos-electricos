*Planteo.*
Con la línea inferior como referencia, la fuente de 24 V (terminal $+$ arriba) fija el nodo superior izquierdo en 24 V.
El resistor de 250 Ω, por el que circula $I_b$ hacia la derecha, llega al nodo $A$, del que baja el resistor de 50 Ω.
La fuente dependiente $60I_b$ une $A$ (terminal $+$) con el nodo $B$ (terminal $-$), del que baja el resistor de 150 Ω.
La fuente dependiente forma un supernodo $A$–$B$ con la restricción $v_A - v_B = 60I_b$.

*Ecuaciones.*
La corriente de control y la LCK en el supernodo (lo que llega por el resistor de 250 Ω baja por los de 50 Ω y 150 Ω):

$$
I_b = \frac{24 - v_A}{250},
\qquad
I_b = \frac{v_A}{50} + \frac{v_B}{150},
\qquad
v_B = v_A - 60I_b
$$

*Solución.*
Se escriben las tensiones en función de $I_b$: $v_A = 24 - 250I_b$ y $v_B = 24 - 310I_b$.
Al reemplazar en la LCK multiplicada por 150: $150I_b = 3(24 - 250I_b) + (24 - 310I_b) = 96 - 1060I_b$, es decir $1210I_b = 96$:

$$
I_b = \frac{96}{1210} = 0.079339\,\text{A} = 79.34\,\text{mA}
$$

Las tensiones de nodo son $v_A = 4.165\,\text{V}$ y $v_B = -0.5950\,\text{V}$.

*Verificación.*
Por análisis de mallas, con $i_1 = I_b$ en la malla izquierda e $i_2$ en la derecha, ambas en sentido horario:

$$
\begin{aligned}
\text{malla 1:}\quad & -24 + 250i_1 + 50(i_1 - i_2) = 0 \\
\text{malla 2:}\quad & 50(i_2 - i_1) + 60i_1 + 150i_2 = 0
\end{aligned}
$$

La malla 2 da $10i_1 + 200i_2 = 0$, es decir $i_2 = -i_1/20$, y la malla 1 queda $302.5\,i_1 = 24$: $i_1 = 0.079339\,\text{A}$, el mismo valor de $I_b$.
