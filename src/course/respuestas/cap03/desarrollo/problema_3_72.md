*Planteo.*
Los cuatro lazos giran en sentido horario: $i_1$, $i_2$ e $i_3$ en la fila inferior, de izquierda a derecha, e $i_4$ arriba.
$i_1$ tiene el resistor de 5 Ω, la fuente de 8 V arriba ($+$ a la derecha) y el resistor de 2 Ω; $i_2$, el de 2 Ω, la fuente de 4 V arriba ($+$ a la derecha) y el de 4 Ω vertical; $i_3$, el de 4 Ω vertical, el de 1 Ω arriba y la fuente de 10 V ($+$ arriba) a la derecha.
$i_4$ tiene arriba el resistor de 4 Ω y abajo la fuente de 4 V y el resistor de 1 Ω, que comparte con $i_2$ y con $i_3$.
$i_2$ e $i_4$ comparten sólo la fuente de 4 V, así que su resistencia común es cero.

*Ecuaciones.*
Por inspección.
En el segundo miembro: $i_1$ recorre la fuente de 8 V de $-$ a $+$ ($+8$); $i_2$ recorre la de 4 V de $-$ a $+$ ($+4$) e $i_4$ la recorre al revés ($-4$); $i_3$ baja por la de 10 V de $+$ a $-$ ($-10$).

$$
\begin{bmatrix}
7 & -2 & 0 & 0 \\
-2 & 6 & -4 & 0 \\
0 & -4 & 5 & -1 \\
0 & 0 & -1 & 5
\end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \\ i_4 \end{bmatrix}
=
\begin{bmatrix} 8 \\ 4 \\ -10 \\ -4 \end{bmatrix}
$$

con $7 = 5 + 2$, $6 = 2 + 4$, $5 = 4 + 1$ y $5 = 4 + 1$.

*Solución.*
El problema pide las ecuaciones; resueltas, el determinante es 352 y

$$
i_1 = 0.7727\,\text{A},
\quad
i_2 = -1.295\,\text{A},
\quad
i_3 = -3.33\,\text{A},
\quad
i_4 = -1.466\,\text{A}
$$

(en fracción, $17/22$, $-57/44$, $-293/88$ y $-129/88$).

*Verificación.*
Balance de potencia: la fuente de 8 V entrega $8 i_1 = 6.182\,\text{W}$; por la de 4 V pasa $i_2 - i_4 = 0.1705\,\text{A}$ de $-$ a $+$, y entrega $0.682\,\text{W}$; por la de 10 V suben $-i_3 = 3.3295\,\text{A}$, y entrega $33.295\,\text{W}$: en total, 40.159 W.
Los resistores absorben $5 i_1^2 + 2 (i_1 - i_2)^2 + 4 (i_2 - i_3)^2 + (i_3 - i_4)^2 + 4 i_4^2 = 2.986 + 8.555 + 16.550 + 3.473 + 8.596 = 40.159\,\text{W}$.
