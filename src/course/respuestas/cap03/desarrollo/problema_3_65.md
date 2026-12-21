*Planteo.*
El circuito tiene cinco lazos, todos en sentido horario: $i_1$, $i_2$ e $i_3$ en la fila inferior, de izquierda a derecha, e $i_4$, $i_5$ en la superior.
La fila media tiene cuatro resistores de 1 Ω; el primero separa $i_1$ de $i_4$, el segundo $i_2$ de $i_4$, el tercero $i_2$ de $i_5$ y el cuarto $i_3$ de $i_5$.
Los resistores de 6 Ω y de 8 Ω verticales separan $i_1$ de $i_2$ e $i_2$ de $i_3$, y el de 2 Ω, $i_4$ de $i_5$.
Las fuentes están cada una en un solo lazo: 12 V en $i_1$ ($+$ arriba), 9 V en $i_3$ ($+$ abajo), 6 V en $i_4$ y 10 V en $i_5$ ($+$ a la derecha).
Cada lazo atraviesa su fuente de $-$ a $+$, así que todas aparecen con signo positivo en el segundo miembro.

*Ecuaciones.*
LTK en cada lazo, escrita por inspección: en la diagonal, la suma de las resistencias del lazo; fuera de ella, menos la resistencia compartida:

$$
\begin{bmatrix}
12 & -6 & 0 & -1 & 0 \\
-6 & 16 & -8 & -1 & -1 \\
0 & -8 & 15 & 0 & -1 \\
-1 & -1 & 0 & 7 & -2 \\
0 & -1 & -1 & -2 & 8
\end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \\ i_4 \\ i_5 \end{bmatrix}
=
\begin{bmatrix} 12 \\ 0 \\ 9 \\ 6 \\ 10 \end{bmatrix}
$$

Por ejemplo, el lazo 1 suma $5 + 1 + 6 = 12\,\Omega$ y el lazo 2, $6 + 1 + 1 + 8 = 16\,\Omega$.

*Solución.*
El determinante de la matriz es 72 175 y el sistema da, en amperes:

$$
i_1 = 2.17,
\quad
i_2 = 1.991,
\quad
i_3 = 1.812,
\quad
i_4 = 2.094,
\quad
i_5 = 2.249
$$

*Verificación.*
Balance de potencia: las fuentes entregan $12 i_1 + 9 i_3 + 6 i_4 + 10 i_5 = 26.04 + 16.31 + 12.56 + 22.49 = 77.40\,\text{W}$.
Los resistores, con la corriente neta de cada rama, absorben

$$
\begin{aligned}
& 5 i_1^2 + 6 i_3^2 + 3 i_4^2 + 4 i_5^2
+ 6 (i_1 - i_2)^2 + 8 (i_2 - i_3)^2 + 2 (i_4 - i_5)^2 \\
& \quad + (i_1 - i_4)^2 + (i_2 - i_4)^2 + (i_2 - i_5)^2 + (i_3 - i_5)^2 = 77.40\,\text{W}
\end{aligned}
$$

La igualdad sólo se da si las cinco corrientes cumplen a la vez las cinco ecuaciones de lazo.
