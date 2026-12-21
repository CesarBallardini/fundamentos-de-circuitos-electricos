*Planteo.*
La referencia es la línea inferior y la fuente de 12 V (terminal $+$ arriba) fija el nodo superior izquierdo en 12 V.
El resistor de 2 Ω une ese nodo con $v_1$; su tensión es $v_o$, con el $+$ del lado de la fuente, así que $v_o = 12 - v_1$.
De $v_1$ baja el resistor de 4 Ω; entre $v_1$ y $v_2$ están el resistor de 8 Ω, por arriba, y la fuente de 3 A, que lleva corriente de $v_1$ a $v_2$.
De $v_2$ baja el resistor de 1 Ω hasta el nodo $Y$ y, de $Y$ a tierra, la fuente dependiente $5v_o$ con el terminal $-$ arriba: $v_Y = -5v_o$.

*Ecuaciones.*
LCK en $v_1$ y en $v_2$, con las corrientes que salen:

$$
\begin{aligned}
\text{nodo } v_1\text{:}\quad & \frac{v_1 - 12}{2} + \frac{v_1}{4} + 3 + \frac{v_1 - v_2}{8} = 0 \\
\text{nodo } v_2\text{:}\quad & \frac{v_2 - v_1}{8} + \frac{v_2 - v_Y}{1} = 3,
\qquad v_Y = -5(12 - v_1) = 5v_1 - 60
\end{aligned}
$$

*Solución.*
Multiplicadas por 8, las ecuaciones quedan

$$
7v_1 - v_2 = 24,
\qquad
-41v_1 + 9v_2 = -456
$$

Con $v_2 = 7v_1 - 24$, la segunda da $22v_1 = -240$:

$$
v_1 = -\frac{120}{11} = -10.91\,\text{V},
\qquad
v_2 = -\frac{1104}{11} = -100.4\,\text{V}
$$

*Verificación.*
Con $v_1 = -10.909\,\text{V}$: $v_o = 22.909\,\text{V}$, $v_Y = -114.545\,\text{V}$, y por el resistor de 1 Ω bajan $-100.364 + 114.545 = 14.182\,\text{A}$.
En $v_2$ llegan los 3 A de la fuente y $(-10.909 + 100.364)/8 = 11.182\,\text{A}$ por el resistor de 8 Ω: suman 14.182 A.
Balance de potencia: la fuente de 12 V entrega $12 \cdot 22.909/2 = 137.45\,\text{W}$ y la dependiente, recorrida de $-$ a $+$ por 14.182 A, entrega $114.545 \cdot 14.182 = 1624.46\,\text{W}$: en total, 1761.92 W.
La fuente de 3 A lleva su corriente de $-10.909\,\text{V}$ a $-100.364\,\text{V}$ y absorbe $3 \cdot 89.455 = 268.36\,\text{W}$; los resistores absorben $2 \cdot 11.4545^2 + 10.909^2/4 + 89.455^2/8 + 14.182^2 = 262.41 + 29.75 + 1000.26 + 201.12 = 1493.55\,\text{W}$; en total, 1761.92 W.
