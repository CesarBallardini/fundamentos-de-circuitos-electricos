*Planteo.*
Es el circuito del problema 3.8, resuelto ahora por lazos.
El lazo $i_1$ (izquierda) pasa por el resistor de 2 Ω, sobre el que se mide $v_o$ ($+$ arriba), el de 3 Ω y la rama central, con la fuente de 3 V (terminal $+$ arriba) sobre el resistor de 1 Ω.
El lazo $i_2$ (derecha) pasa por la rama central, el resistor de 5 Ω y la fuente dependiente $4v_o$ (terminal $+$ arriba).
Los dos lazos giran en sentido horario: $i_1$ sube por el resistor de 2 Ω y baja por la rama central, e $i_2$ sube por la rama central y baja por la fuente dependiente.
Como $i_1$ sube por el resistor de 2 Ω, entra por su terminal $-$, y la variable de control es $v_o = -2 i_1$.

*Ecuaciones.*
LTK en cada lazo, con las caídas en el sentido del lazo:

$$
\begin{aligned}
\text{lazo 1:}\quad & 2 i_1 + 3 i_1 + 3 + 1 (i_1 - i_2) = 0 \\
\text{lazo 2:}\quad & 1 (i_2 - i_1) - 3 + 5 i_2 + 4 v_o = 0
\end{aligned}
$$

Con $4 v_o = -8 i_1$:

$$
\begin{bmatrix} 6 & -1 \\ -9 & 6 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \end{bmatrix}
=
\begin{bmatrix} -3 \\ 3 \end{bmatrix}
$$

*Solución.*
La primera ecuación da $i_2 = 6 i_1 + 3$; en la segunda, $-9 i_1 + 36 i_1 + 18 = 3$, es decir $27 i_1 = -15$:

$$
i_1 = -\frac{5}{9} = -0.5556\,\text{A},
\qquad
i_2 = 6 i_1 + 3 = -\frac{1}{3}\,\text{A}
$$

$$
v_o = -2 i_1 = \frac{10}{9} = 1.111\,\text{V}
$$

*Verificación.*
Por análisis nodal, con la línea inferior como referencia, $v_o$ en el nodo superior izquierdo, $v_a$ en el central y $4v_o$ en el de la derecha.
La LCK en el nodo $v_o$, $v_o/2 + (v_o - v_a)/3 = 0$, da $v_a = 2.5\,v_o$.
La LCK en $v_a$, donde la rama central lleva $(v_a - 3)/1$ hacia abajo, es

$$
\frac{v_a - v_o}{3} + (v_a - 3) + \frac{v_a - 4 v_o}{5} = 0
\quad\Rightarrow\quad
0.5\,v_o + 2.5\,v_o - 3 - 0.3\,v_o = 0
\quad\Rightarrow\quad
v_o = \frac{3}{2.7} = 1.111\,\text{V}
$$

Con $v_a = 2.778\,\text{V}$, por la rama central bajan $v_a - 3 = -0.2222\,\text{A}$, que es $i_1 - i_2 = -5/9 + 1/3$.
