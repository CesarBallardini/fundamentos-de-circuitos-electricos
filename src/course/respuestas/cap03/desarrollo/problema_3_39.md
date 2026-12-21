*Planteo.*
El lazo $i_1$ (izquierda) pasa por la fuente de 10 V (terminal $+$ arriba), el resistor de 4 Ω, la fuente dependiente $2I_x$ (terminal $+$ a la derecha) y el resistor central de 6 Ω.
El lazo $i_2$ (derecha) pasa por el resistor de 6 Ω, el de 2 Ω y la fuente de 12 V (terminal $+$ arriba).
Los dos lazos giran en sentido horario, como en la figura; por el resistor de 6 Ω $i_1$ baja e $i_2$ sube, así que la variable de control es $I_x = i_1 - i_2$.

*Ecuaciones.*
LTK en cada lazo, con las caídas en el sentido del lazo; $i_1$ atraviesa la fuente dependiente de $-$ a $+$, es decir, con una subida de $2I_x$:

$$
\begin{aligned}
\text{lazo 1:}\quad & -10 + 4 i_1 - 2 I_x + 6 (i_1 - i_2) = 0 \\
\text{lazo 2:}\quad & 6 (i_2 - i_1) + 2 i_2 + 12 = 0
\end{aligned}
$$

Con $I_x = i_1 - i_2$, el lazo 1 queda $4 i_1 + 4 (i_1 - i_2) = 10$:

$$
\begin{bmatrix} 8 & -4 \\ -6 & 8 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \end{bmatrix}
=
\begin{bmatrix} 10 \\ -12 \end{bmatrix}
$$

*Solución.*
El determinante es $8 \cdot 8 - (-4)(-6) = 40$, y por Cramer

$$
i_1 = \frac{10 \cdot 8 - (-4)(-12)}{40} = \frac{32}{40} = 0.8\,\text{A},
\qquad
i_2 = \frac{8 \cdot (-12) - (-6) \cdot 10}{40} = -\frac{36}{40} = -0.9\,\text{A}
$$

La variable de control vale $I_x = 0.8 + 0.9 = 1.7\,\text{A}$.

*Verificación.*
Por análisis nodal, con la línea inferior como referencia y $v_a$ en el nodo superior del resistor de 6 Ω: $I_x = v_a/6$, y el nodo entre el resistor de 4 Ω y la fuente dependiente está a $v_a - 2I_x = 2v_a/3$.
La LCK en $v_a$ iguala la corriente que llega por el resistor de 4 Ω con las que salen por los de 6 Ω y 2 Ω:

$$
\frac{10 - 2v_a/3}{4} = \frac{v_a}{6} + \frac{v_a - 12}{2}
\quad\Rightarrow\quad
30 - 2v_a = 8v_a - 72
\quad\Rightarrow\quad
v_a = 10.2\,\text{V}
$$

Por el resistor de 4 Ω llegan $(10 - 6.8)/4 = 0.8\,\text{A} = i_1$, y por el de 2 Ω salen $(10.2 - 12)/2 = -0.9\,\text{A} = i_2$; $I_x = 10.2/6 = 1.7\,\text{A}$.
