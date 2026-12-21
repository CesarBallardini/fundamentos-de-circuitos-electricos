*Planteo.*
El lazo $i_1$ (izquierda) pasa por la fuente de 12 V (terminal $+$ arriba), el resistor de 20 Ω y el de 30 Ω vertical.
El lazo $i_2$ (centro) pasa por el resistor de 30 Ω vertical, el de 30 Ω superior, el de 40 Ω vertical y, en el borde inferior, la fuente de 8 V (terminal $+$ a la izquierda).
El lazo $i_3$ (derecha) pasa por el resistor de 40 Ω, el de 10 Ω y la fuente de 6 V (terminal $-$ arriba).
Los tres giran en sentido horario, como en la figura.

*Ecuaciones.*
LTK en cada lazo, con las caídas en el sentido del lazo.
$i_2$ recorre el borde inferior hacia la izquierda y cruza la fuente de 8 V de $-$ a $+$; $i_3$ baja por la fuente de 6 V, también de $-$ a $+$:

$$
\begin{aligned}
\text{lazo 1:}\quad & -12 + 20 i_1 + 30 (i_1 - i_2) = 0 \\
\text{lazo 2:}\quad & 30 i_2 + 40 (i_2 - i_3) - 8 + 30 (i_2 - i_1) = 0 \\
\text{lazo 3:}\quad & 10 i_3 - 6 + 40 (i_3 - i_2) = 0
\end{aligned}
$$

es decir

$$
\begin{bmatrix} 50 & -30 & 0 \\ -30 & 100 & -40 \\ 0 & -40 & 50 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \end{bmatrix}
=
\begin{bmatrix} 12 \\ 8 \\ 6 \end{bmatrix}
$$

*Solución.*
Los lazos 1 y 3 dan $i_1 = (12 + 30 i_2)/50$ e $i_3 = (6 + 40 i_2)/50$.
Al reemplazarlos en el lazo 2 y multiplicar por 50:

$$
-30(12 + 30 i_2) + 5000 i_2 - 40(6 + 40 i_2) = 400
\quad\Rightarrow\quad
2500 i_2 = 1000
$$

$$
i_1 = 0.48\,\text{A},
\qquad
i_2 = 0.4\,\text{A},
\qquad
i_3 = 0.44\,\text{A}
$$

*Verificación.*
Balance de potencia: la fuente de 12 V entrega $12 \cdot 0.48 = 5.76\,\text{W}$; la de 8 V, recorrida de $-$ a $+$ por 0.4 A, $3.2\,\text{W}$; la de 6 V, recorrida de $-$ a $+$ por 0.44 A, $2.64\,\text{W}$; en total, $11.6\,\text{W}$.
Los resistores absorben $20 \cdot 0.48^2 + 30 \cdot 0.08^2 + 30 \cdot 0.4^2 + 40 \cdot 0.04^2 + 10 \cdot 0.44^2 = 4.608 + 0.192 + 4.8 + 0.064 + 1.936 = 11.6\,\text{W}$ (20 Ω, 30 Ω vertical, 30 Ω superior, 40 Ω y 10 Ω).
