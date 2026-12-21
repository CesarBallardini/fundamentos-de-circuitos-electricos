*Planteo.*
Errata del enunciado: pide $i_1$, pero la figura sólo marca $i_o$; se toma $i_1 = i_o$.
Con la línea inferior como referencia, el conductor superior forma el nodo $T$, del que bajan el resistor de 4 Ω hacia el nodo $A$, el de 2 Ω hacia el nodo $B$ y el de 8 Ω a tierra.
La fuente de 60 V (terminal $+$ arriba) fija $v_A = 60\,\text{V}$; el resistor de 10 Ω une $A$ con $B$, y la fuente dependiente $3i_o$ inyecta corriente en $B$ desde tierra.
La corriente $i_o$ recorre el conductor superior hacia la derecha: es la que sube por el resistor de 4 Ω, $i_o = (60 - v_T)/4$.

*Ecuaciones.*
LCK en $T$ y en $B$, con las corrientes de los resistores que salen de cada nodo:

$$
\begin{aligned}
\text{nodo } T\text{:}\quad & \frac{v_T - 60}{4} + \frac{v_T - v_B}{2} + \frac{v_T}{8} = 0 \\
\text{nodo } B\text{:}\quad & \frac{v_B - 60}{10} + \frac{v_B - v_T}{2} = 3i_o = \frac{3(60 - v_T)}{4}
\end{aligned}
$$

*Solución.*
Al ordenar los términos:

$$
\begin{bmatrix} 0.875 & -0.5 \\ 0.25 & 0.6 \end{bmatrix}
\begin{bmatrix} v_T \\ v_B \end{bmatrix}
=
\begin{bmatrix} 15 \\ 51 \end{bmatrix}
$$

El determinante es $0.875 \cdot 0.6 + 0.5 \cdot 0.25 = 0.65$, y por Cramer

$$
v_T = \frac{15 \cdot 0.6 + 0.5 \cdot 51}{0.65} = \frac{690}{13} = 53.077\,\text{V},
\qquad
v_B = \frac{0.875 \cdot 51 - 15 \cdot 0.25}{0.65} = \frac{1635}{26} = 62.885\,\text{V}
$$

$$
i_1 = i_o = \frac{60 - 53.077}{4} = \frac{45}{26} = 1.731\,\text{A}
$$

*Verificación.*
LCK en $T$ con las corrientes que llegan: $i_o = 1.7308\,\text{A}$ por el resistor de 4 Ω y $(62.885 - 53.077)/2 = 4.9038\,\text{A}$ por el de 2 Ω suman 6.6346 A, los mismos que bajan por el de 8 Ω, $53.077/8 = 6.6346\,\text{A}$.
Balance de potencia: la fuente de 60 V entrega $60(1.7308 - 0.2885) = 86.54\,\text{W}$, porque por el resistor de 10 Ω vuelven 0.2885 A de $B$ a $A$, y la dependiente entrega $62.885 \cdot 5.1923 = 326.52\,\text{W}$: en total, 413.05 W.
Los resistores absorben $4 \cdot 1.7308^2 + 2 \cdot 4.9038^2 + 53.077^2/8 + 2.8846^2/10 = 11.982 + 48.094 + 352.15 + 0.8321 = 413.05\,\text{W}$.
