*Planteo.*
El lazo $i_1$ (izquierda) pasa por la fuente de 12 V (terminal $+$ arriba), el resistor de 3 Ω, sobre el que se mide $v_o$ ($+$ a la izquierda), y el resistor central de 8 Ω.
El lazo $i_2$ (derecha) pasa por el resistor de 8 Ω, el de 6 Ω y la fuente dependiente $2v_o$ (terminal $+$ arriba).
Los dos giran en sentido horario; $i_1$ atraviesa el resistor de 3 Ω de $+$ a $-$, así que $v_o = 3 i_1$.

*Ecuaciones.*
LTK en cada lazo, con las caídas en el sentido del lazo; $i_2$ baja por la fuente dependiente de $+$ a $-$:

$$
\begin{aligned}
\text{lazo 1:}\quad & -12 + 3 i_1 + 8 (i_1 - i_2) = 0 \\
\text{lazo 2:}\quad & 8 (i_2 - i_1) + 6 i_2 + 2 v_o = 0
\end{aligned}
$$

Con $2 v_o = 6 i_1$:

$$
\begin{bmatrix} 11 & -8 \\ -2 & 14 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \end{bmatrix}
=
\begin{bmatrix} 12 \\ 0 \end{bmatrix}
$$

*Solución.*
El lazo 2 da $i_1 = 7 i_2$; en el lazo 1, $77 i_2 - 8 i_2 = 12$:

$$
i_2 = \frac{12}{69} = \frac{4}{23} = 0.1739\,\text{A},
\qquad
i_1 = \frac{28}{23} = 1.217\,\text{A}
$$

La variable de control vale $v_o = 84/23 = 3.6522\,\text{V}$.

*Verificación.*
Por análisis nodal, con la línea inferior como referencia y $v_a$ en el nodo superior del resistor de 8 Ω: $v_o = 12 - v_a$, y el terminal $+$ de la fuente dependiente está a $2v_o = 24 - 2v_a$.
LCK en $v_a$, con las corrientes que salen:

$$
\frac{v_a - 12}{3} + \frac{v_a}{8} + \frac{v_a - (24 - 2v_a)}{6} = 0
\quad\Rightarrow\quad
23 v_a = 192,
\quad
v_a = 8.3478\,\text{V}
$$

Por el resistor de 3 Ω llegan $(12 - 8.3478)/3 = 1.2174\,\text{A} = i_1$, y por el de 6 Ω salen $(8.3478 - 7.3043)/6 = 0.17391\,\text{A} = i_2$.
