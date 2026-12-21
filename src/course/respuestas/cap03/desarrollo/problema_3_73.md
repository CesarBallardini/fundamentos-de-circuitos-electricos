*Planteo.*
El circuito es una grilla de 2 × 2 lazos, todos en sentido horario: $i_1$ arriba a la izquierda, $i_2$ arriba a la derecha, $i_3$ abajo a la izquierda e $i_4$ abajo a la derecha.
$i_1$ tiene la fuente de 6 V ($+$ arriba) a la izquierda, 2 Ω arriba, 3 Ω a la derecha (común con $i_2$) y 4 Ω abajo (común con $i_3$).
$i_2$ tiene 5 Ω arriba y la fuente de 4 V a la derecha, con el $-$ arriba; su borde inferior es un conductor, así que no comparte resistencia con $i_4$.
$i_3$ tiene 1 Ω a la izquierda, 1 Ω a la derecha (común con $i_4$) y la fuente de 2 V abajo ($+$ a la izquierda); $i_4$, además, 1 Ω a la derecha y la fuente de 3 V abajo ($+$ a la derecha).

*Ecuaciones.*
Por inspección.
En el segundo miembro: $i_1$ sube por la fuente de 6 V de $-$ a $+$ ($+6$); $i_2$ baja por la de 4 V de $-$ a $+$ ($+4$); $i_3$ va hacia la izquierda por la de 2 V, de $-$ a $+$ ($+2$); $i_4$ va hacia la izquierda por la de 3 V, de $+$ a $-$ ($-3$).

$$
\begin{aligned}
9 i_1 - 3 i_2 - 4 i_3 &= 6 \\
-3 i_1 + 8 i_2 &= 4 \\
-4 i_1 + 6 i_3 - i_4 &= 2 \\
-i_3 + 2 i_4 &= -3
\end{aligned}
$$

con $9 = 2 + 3 + 4$, $8 = 3 + 5$, $6 = 4 + 1 + 1$ y $2 = 1 + 1$.

*Solución.*
El problema pide las ecuaciones; resueltas, el determinante es 437 y

$$
i_1 = \frac{692}{437} = 1.584\,\text{A},
\quad
i_2 = \frac{478}{437} = 1.094\,\text{A},
\quad
i_3 = \frac{543}{437} = 1.243\,\text{A},
\quad
i_4 = -\frac{384}{437} = -0.8787\,\text{A}
$$

*Verificación.*
Sustitución en la última ecuación: $-543 + 2(-384) = -1311 = -3 \cdot 437$.
Balance de potencia: las fuentes entregan $6 i_1 + 4 i_2 + 2 i_3 - 3 i_4 = 9.501 + 4.375 + 2.485 + 2.636 = 18.998\,\text{W}$.
Los resistores absorben $2 i_1^2 + 3 (i_1 - i_2)^2 + 4 (i_1 - i_3)^2 + 5 i_2^2 + i_3^2 + (i_3 - i_4)^2 + i_4^2 = 5.015 + 0.719 + 0.465 + 5.982 + 1.544 + 4.500 + 0.772 = 18.998\,\text{W}$.
