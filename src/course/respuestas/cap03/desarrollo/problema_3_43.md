*Planteo.*
A la izquierda hay dos fuentes de 80 V en serie, cada una con el terminal $+$ arriba; el nodo $M$ entre ellas se une por un resistor de 20 Ω al centro $S$ de una estrella, cuyos otros dos brazos, de 30 Ω, llegan a los nodos $a$ (arriba a la derecha) y $b$ (abajo a la derecha).
El resistor de 20 Ω superior une la fuente de arriba con $a$; el de 20 Ω inferior, la fuente de abajo con $b$; el de 30 Ω del lado derecho une $a$ con $b$, con $v_{ab}$ ($+$ en $a$) e $i_o$ hacia abajo.
Los lazos giran en sentido horario: $i_1$ arriba (fuente superior, 20 Ω superior, brazo $a$–$S$ y brazo $S$–$M$), $i_2$ abajo (fuente inferior, brazo $M$–$S$, brazo $S$–$b$ y 20 Ω inferior) e $i_3$ en el triángulo de la derecha ($a$, $S$, $b$).
El lado derecho sólo pertenece al lazo 3, que lo recorre hacia abajo: $i_o = i_3$ y $v_{ab} = 30\,i_o$.

*Ecuaciones.*
LTK en cada lazo, con las caídas en el sentido del lazo:

$$
\begin{aligned}
\text{lazo 1:}\quad & -80 + 20 i_1 + 30 (i_1 - i_3) + 20 (i_1 - i_2) = 0 \\
\text{lazo 2:}\quad & -80 + 20 (i_2 - i_1) + 30 (i_2 - i_3) + 20 i_2 = 0 \\
\text{lazo 3:}\quad & 30 i_3 + 30 (i_3 - i_2) + 30 (i_3 - i_1) = 0
\end{aligned}
$$

es decir

$$
\begin{bmatrix} 70 & -20 & -30 \\ -20 & 70 & -30 \\ -30 & -30 & 90 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \end{bmatrix}
=
\begin{bmatrix} 80 \\ 80 \\ 0 \end{bmatrix}
$$

*Solución.*
Los lazos 1 y 2 se intercambian al intercambiar $i_1$ e $i_2$, con el mismo término independiente, así que $i_1 = i_2$.
Con $i_1 = i_2 = x$, el lazo 3 da $90 i_3 = 60 x$, es decir $x = 1.5\,i_3$, y el lazo 1, $50 x - 30 i_3 = 80$:

$$
75 i_3 - 30 i_3 = 80
\quad\Rightarrow\quad
i_o = i_3 = \frac{16}{9} = 1.778\,\text{A},
\qquad
i_1 = i_2 = \frac{8}{3} = 2.667\,\text{A}
$$

$$
v_{ab} = 30 \cdot \frac{16}{9} = \frac{160}{3} = 53.33\,\text{V}
$$

*Verificación.*
Como $i_1 = i_2$, el resistor de 20 Ω entre $M$ y $S$ no conduce y puede quitarse.
Queda una sola fuente de 160 V con los dos resistores de 20 Ω en serie y, entre $a$ y $b$, el resistor de 30 Ω en paralelo con los dos brazos de 30 Ω en serie:

$$
R_{ab} = \frac{30 \cdot 60}{30 + 60} = 20\,\Omega,
\qquad
i = \frac{160}{20 + 20 + 20} = \frac{8}{3}\,\text{A},
\qquad
v_{ab} = 20 \cdot \frac{8}{3} = 53.33\,\text{V}
$$

e $i_o = 53.33/30 = 1.778\,\text{A}$.
Con el borne inferior de las fuentes como referencia, $v_b = 20 \cdot 8/3 = 53.33\,\text{V}$, $v_a = 106.67\,\text{V}$ y $S$, en el punto medio de los dos brazos iguales, queda a 80 V, la misma tensión que $M$: el resistor quitado, en efecto, no tiene tensión.
