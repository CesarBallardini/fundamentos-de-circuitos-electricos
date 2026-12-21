*Planteo.*
El circuito tiene tres lazos, todos en sentido horario: $i_1$ abajo a la izquierda (resistor de 1 Ω, resistor de 4 Ω y fuente de 10 V), $i_2$ abajo a la derecha (fuente de 10 V, resistor de 8 Ω y resistor de 2 Ω) e $i_3$ arriba (fuente dependiente $0.5i_o$ y los resistores de 4 Ω y de 8 Ω).
La fuente de 10 V tiene el terminal $+$ arriba.
$i_1$ sube por el resistor de 1 Ω, así que $i_o$, que baja por él, vale $-i_1$.
La fuente dependiente está sola en el borde superior del lazo 3 y lleva su corriente de izquierda a derecha, el mismo sentido de $i_3$.
Se piden las potencias de los cuatro resistores, $p = Ri^2$ con la corriente neta de cada uno.

*Ecuaciones.*
La fuente dependiente fija la corriente del lazo 3:

$$
i_3 = 0.5\, i_o = -0.5\, i_1
$$

LTK en los lazos 1 y 2; $i_1$ atraviesa la fuente de 10 V de $+$ a $-$ e $i_2$, de $-$ a $+$:

$$
\begin{aligned}
\text{lazo 1:}\quad & 1\, i_1 + 4 (i_1 - i_3) + 10 = 0 \\
\text{lazo 2:}\quad & -10 + 8 (i_2 - i_3) + 2\, i_2 = 0
\end{aligned}
$$

*Solución.*
Con $i_3 = -0.5 i_1$, el lazo 1 queda $5 i_1 + 2 i_1 = -10$:

$$
i_1 = -\frac{10}{7} = -1.4286\,\text{A},
\qquad
i_3 = \frac{5}{7} = 0.7143\,\text{A},
\qquad
i_2 = \frac{10 + 8 i_3}{10} = \frac{11}{7} = 1.5714\,\text{A}
$$

Las corrientes de los resistores compartidos son $i_1 - i_3 = -15/7\,\text{A}$ (4 Ω) e $i_2 - i_3 = 6/7\,\text{A}$ (8 Ω), y las potencias:

$$
\begin{aligned}
p_{1\Omega} &= 1 \cdot (10/7)^2 = 100/49 = 2.041\,\text{W} \\
p_{4\Omega} &= 4 \cdot (15/7)^2 = 900/49 = 18.37\,\text{W} \\
p_{8\Omega} &= 8 \cdot (6/7)^2 = 288/49 = 5.878\,\text{W} \\
p_{2\Omega} &= 2 \cdot (11/7)^2 = 242/49 = 4.939\,\text{W}
\end{aligned}
$$

*Verificación.*
Las tensiones de nodo, con la línea inferior como referencia: el nodo izquierdo de la fila media está a $1 \cdot i_o = 10/7\,\text{V}$, el central a 10 V y el derecho a $2 i_2 = 22/7\,\text{V}$; por el resistor de 4 Ω pasan $(10 - 10/7)/4 = 15/7\,\text{A}$ del centro hacia la izquierda, lo mismo que da el análisis de lazos.
Balance de potencia: por la fuente de 10 V suben $i_2 - i_1 = 3\,\text{A}$ y entrega $10 \cdot 3 = 30\,\text{W}$; la fuente dependiente lleva $5/7\,\text{A}$ de $10/7\,\text{V}$ a $22/7\,\text{V}$ y entrega $(5/7)(12/7) = 60/49 = 1.224\,\text{W}$.
En total se entregan $1530/49 = 31.22\,\text{W}$, igual a la suma de las cuatro potencias, $(100 + 900 + 288 + 242)/49$.
