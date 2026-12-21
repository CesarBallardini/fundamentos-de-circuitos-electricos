*Planteo.*
La referencia es la línea inferior; de $v_1$, $v_2$ y $v_3$ bajan resistores de 4 Ω, 1 Ω y 4 Ω, y por el de $v_3$ circula $i$ hacia abajo: $i = v_3/4$.
La fuente de 12 V une $v_1$ (terminal $+$) con $v_3$ (terminal $-$) y la fuente dependiente $2i$ une $v_1$ (terminal $+$) con $v_2$ (terminal $-$); el resistor de 2 Ω une $v_2$ con $v_3$.
Las dos fuentes de tensión unen los tres nodos en un solo supernodo, con dos restricciones; la tercera ecuación es la LCK del supernodo, en la que el resistor de 2 Ω, interno, no aparece.

*Ecuaciones.*

$$
\begin{aligned}
\text{supernodo:}\quad & \frac{v_1}{4} + \frac{v_2}{1} + \frac{v_3}{4} = 0 \\
\text{fuente de 12 V:}\quad & v_1 - v_3 = 12 \\
\text{fuente dependiente:}\quad & v_1 - v_2 = 2i = \frac{v_3}{2}
\end{aligned}
$$

*Solución.*
Con $v_3 = v_1 - 12$, la segunda restricción da $v_2 = v_1 - (v_1 - 12)/2 = (v_1 + 12)/2$.
La LCK, multiplicada por 4, queda $v_1 + 2(v_1 + 12) + (v_1 - 12) = 0$, es decir $4v_1 = -12$:

$$
v_1 = -3\,\text{V},
\qquad
v_2 = 4.5\,\text{V},
\qquad
v_3 = -15\,\text{V}
$$

con $i = -3.75\,\text{A}$ y $2i = -7.5\,\text{V}$.

*Verificación.*
Corrientes de rama: por el resistor de 2 Ω circulan $(4.5 + 15)/2 = 9.75\,\text{A}$ de $v_2$ a $v_3$; por la fuente de 12 V suben de $v_3$ a $v_1$ $9.75 + 3.75 = 13.5\,\text{A}$, y por la dependiente pasan de $v_1$ a $v_2$ $13.5 + 0.75 = 14.25\,\text{A}$.
En $v_2$ llegan esos 14.25 A y salen $4.5/1 = 4.5\,\text{A}$ y 9.75 A: la LCK se cumple.
Balance de potencia: la fuente de 12 V, recorrida de $-$ a $+$, entrega $12 \cdot 13.5 = 162\,\text{W}$, y la dependiente lleva su corriente de $-3\,\text{V}$ a $4.5\,\text{V}$ y entrega $7.5 \cdot 14.25 = 106.875\,\text{W}$: en total, 268.875 W.
Los resistores absorben $3^2/4 + 4.5^2/1 + 19.5^2/2 + 15^2/4 = 2.25 + 20.25 + 190.125 + 56.25 = 268.875\,\text{W}$.
