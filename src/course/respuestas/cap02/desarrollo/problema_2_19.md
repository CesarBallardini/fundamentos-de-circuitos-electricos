*Planteo.*
El circuito es una sola malla: la fuente de 12 V a la izquierda (con el $+$ arriba), la de 10 V arriba (con el $+$ a la izquierda), el resistor de 3 Ω a la derecha, por el que $I$ baja, y abajo la fuente de $-8$ V (con el $+$ a la izquierda).
$I$ recorre la malla en sentido horario.
La potencia suministrada por una fuente es $v\,i$ con $i$ saliendo por su terminal $+$; un valor negativo indica que la fuente absorbe.

*Ecuaciones.*
LTK en sentido horario; la fuente de abajo se atraviesa de $-$ a $+$, así que su término es $-(-8)$:

$$
-12 + 10 + 3I - (-8) = 0
$$

*Solución.*

$$
I = \frac{12 - 10 - 8}{3} = -2\,\text{A}
$$

La corriente circula en sentido antihorario.
Potencias:

$$
\begin{aligned}
p_{3\,\Omega} &= 3I^2 = 12\,\text{W} \\
p_{\text{sum},\,12\,\text{V}} &= 12\,I = -24\,\text{W} \\
p_{\text{sum},\,10\,\text{V}} &= -10\,I = 20\,\text{W} \\
p_{\text{sum},\,-8\,\text{V}} &= (-8)\,I = 16\,\text{W}
\end{aligned}
$$

En la de 12 V, $I$ sale por el $+$; en la de 10 V entra por el $+$ (de ahí el signo menos); en la de abajo sale por el $+$, a la izquierda.
La fuente de 12 V absorbe 24 W: se carga.

*Verificación.*
Las fuentes suministran $-24 + 20 + 16 = 12\,\text{W}$, la potencia que disipa el resistor.
Recorrida en sentido antihorario, el de la corriente de 2 A, la malla tiene subidas de 10 V y de 8 V en las fuentes de arriba y de abajo, y caídas de 12 V en la fuente de la izquierda y de $3 \cdot 2 = 6\,\text{V}$ en el resistor: $10 + 8 = 12 + 6$.
