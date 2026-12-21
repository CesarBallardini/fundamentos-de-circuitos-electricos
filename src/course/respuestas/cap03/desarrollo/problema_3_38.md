*Planteo.*
El circuito es una grilla de cuatro ventanas con lazos horarios: $i_1$ arriba a la izquierda, $i_2$ arriba a la derecha, $i_3$ abajo a la izquierda e $i_4$ abajo a la derecha.
Arriba, el lazo $i_1$ tiene la fuente de 24 V (terminal $+$ arriba) y el resistor de 4 Ω, y el $i_2$ los resistores de 3 Ω y de 1 Ω; los separa la fuente de 4 A, que apunta hacia arriba.
La fila media tiene dos resistores de 2 Ω: el izquierdo entre $i_1$ e $i_3$ y el derecho entre $i_2$ e $i_4$.
Abajo, el lazo $i_3$ tiene el resistor de 1 Ω izquierdo y la fuente de 2 A del borde inferior, que apunta a la derecha; el $i_4$, la fuente de 9 V (terminal $+$ arriba) y el resistor de 4 Ω inferior; los separa el resistor de 1 Ω central, por el que $I_o$ baja.

*Ecuaciones.*
La fuente de 4 A es compartida: $i_1$ la recorre hacia abajo e $i_2$ hacia arriba, así que $i_2 - i_1 = 4$, y los lazos 1 y 2 forman un superlazo.
La fuente de 2 A está sólo en el lazo 3, cuyo borde inferior se recorre hacia la izquierda: $i_3 = -2\,\text{A}$.
LTK en el superlazo (24 V, 4 Ω, 3 Ω, 1 Ω y los dos resistores de 2 Ω) y en el lazo 4, con las caídas en el sentido del lazo:

$$
\begin{aligned}
\text{superlazo:}\quad & -24 + 4 i_1 + 3 i_2 + 1 \cdot i_2 + 2 (i_2 - i_4) + 2 (i_1 - i_3) = 0 \\
\text{lazo 4:}\quad & 2 (i_4 - i_2) + 9 + 4 i_4 + 1 \cdot (i_4 - i_3) = 0
\end{aligned}
$$

es decir $6 i_1 + 6 i_2 - 2 i_3 - 2 i_4 = 24$ y $-2 i_2 - i_3 + 7 i_4 = -9$.

*Solución.*
Con $i_2 = i_1 + 4$ e $i_3 = -2$, el superlazo queda $12 i_1 + 28 - 2 i_4 = 24$, es decir $i_4 = 6 i_1 + 2$, y el lazo 4, $-2 i_1 + 7 i_4 = -3$.
Al reemplazar: $-2 i_1 + 42 i_1 + 14 = -3$, de donde $40 i_1 = -17$:

$$
i_1 = -0.425\,\text{A},
\qquad
i_2 = 3.575\,\text{A},
\qquad
i_3 = -2\,\text{A},
\qquad
i_4 = -0.55\,\text{A}
$$

Por el resistor de 1 Ω central, $i_3$ baja e $i_4$ sube:

$$
I_o = i_3 - i_4 = -2 + 0.55 = -1.45\,\text{A}
$$

*Verificación.*
Con el nodo inferior central como referencia, las corrientes de lazo dan las tensiones: $-1.45\,\text{V}$ en el nodo central, $-4.6\,\text{V}$ en el izquierdo de la fila media, $6.8\,\text{V}$ en el derecho, $19.4\,\text{V}$ en la esquina superior izquierda, $21.1\,\text{V}$ en el extremo superior de la fuente de 4 A y $-6.6\,\text{V}$ en el extremo izquierdo de la fuente de 2 A.
La LTK por la fuente de 9 V y el resistor de 4 Ω inferior cierra: $6.8 - 9 = -2.2\,\text{V} = 4 \cdot i_4$.
Balance de potencia: la fuente de 4 A entrega $4 \cdot (21.1 + 1.45) = 90.2\,\text{W}$, la de 2 A $2 \cdot 6.6 = 13.2\,\text{W}$ y la de 9 V, recorrida hacia arriba por 0.55 A, $4.95\,\text{W}$; la de 24 V, recorrida hacia abajo por 0.425 A, absorbe $10.2\,\text{W}$.
Entregan en neto $98.15\,\text{W}$, y los resistores absorben $0.7225 + 38.342 + 12.781 + 4.961 + 34.031 + 4 + 2.1025 + 1.21 = 98.15\,\text{W}$ (4 Ω superior, 3 Ω, 1 Ω derecho, los dos de 2 Ω, 1 Ω izquierdo, 1 Ω central y 4 Ω inferior).
