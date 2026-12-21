*Planteo.*
El lazo $i_1$ (izquierda) pasa por la fuente de 12 V (terminal $+$ arriba), el resistor de 1 kΩ superior y la rama central izquierda, con un resistor de 1 kΩ sobre la fuente de 10 V (terminal $+$ arriba).
El lazo $i_2$ (centro) pasa por esa rama, el resistor de 1 kΩ superior y el de 1 kΩ vertical de la derecha.
El lazo $i_3$ (derecha) pasa por el resistor de 1 kΩ vertical, el de 1 kΩ superior y la fuente de 12 V del borde derecho (terminal $-$ arriba).
Los tres giran en sentido horario, como en la figura.

*Ecuaciones.*
LTK en cada lazo, en kΩ y mA, con las caídas en el sentido del lazo; $i_1$ baja por la fuente de 10 V de $+$ a $-$, e $i_3$ baja por la fuente de 12 V de $-$ a $+$:

$$
\begin{aligned}
\text{lazo 1:}\quad & -12 + 1 \cdot i_1 + 1 \cdot (i_1 - i_2) + 10 = 0 \\
\text{lazo 2:}\quad & -10 + 1 \cdot (i_2 - i_1) + 1 \cdot i_2 + 1 \cdot (i_2 - i_3) = 0 \\
\text{lazo 3:}\quad & 1 \cdot (i_3 - i_2) + 1 \cdot i_3 - 12 = 0
\end{aligned}
$$

es decir

$$
\begin{bmatrix} 2 & -1 & 0 \\ -1 & 3 & -1 \\ 0 & -1 & 2 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \end{bmatrix}
=
\begin{bmatrix} 2 \\ 10 \\ 12 \end{bmatrix}
$$

*Solución.*
Los lazos 1 y 3 dan $i_1 = (2 + i_2)/2$ e $i_3 = (12 + i_2)/2$; en el lazo 2, $-7 - i_2 + 3 i_2 = 10$, es decir $2 i_2 = 17$:

$$
i_1 = 5.25\,\text{mA},
\qquad
i_2 = 8.5\,\text{mA},
\qquad
i_3 = 10.25\,\text{mA}
$$

*Verificación.*
Balance de potencia, en mW: la fuente de 12 V de la izquierda entrega $12 \cdot 5.25 = 63$; por la de 10 V suben $i_2 - i_1 = 3.25\,\text{mA}$, de $-$ a $+$, y entrega $32.5$; la de 12 V de la derecha, recorrida de $-$ a $+$ por $i_3$, entrega $12 \cdot 10.25 = 123$.
En total, $218.5\,\text{mW}$.
Los cinco resistores de 1 kΩ absorben $5.25^2 + 3.25^2 + 8.5^2 + 1.75^2 + 10.25^2 = 27.5625 + 10.5625 + 72.25 + 3.0625 + 105.0625 = 218.5\,\text{mW}$.
