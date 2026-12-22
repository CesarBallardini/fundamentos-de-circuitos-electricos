*Planteo.*
La fuente de 120 V (con el $+$ arriba) y el resistor de 20 Ω llegan al nodo $m$.
Entre $m$ y el terminal $a$ están en paralelo el resistor de 40 Ω y la fuente de 2 A, con la flecha de $a$ hacia $m$; de $a$ baja el resistor de 12 Ω hasta la línea inferior, que es el terminal $b$.
$I_N$ es la corriente de cortocircuito de $a$ a $b$ y $R_N$ la resistencia entre $a$ y $b$ con las fuentes apagadas.

*Ecuaciones.*
Con $a$ en cortocircuito con $b$, el resistor de 12 Ω queda anulado y $v_a = 0$; LCK en $m$, donde entran los 2 A de la fuente:

$$
\frac{v_m - 120}{20} + \frac{v_m}{40} = 2
$$

La corriente por el corto es la que llega a $a$ por el resistor de 40 Ω menos la que se lleva la fuente de 2 A:

$$
I_N = \frac{v_m}{40} - 2
$$

Con la fuente de 120 V en cortocircuito y la de 2 A abierta:

$$
R_N = 12 \parallel (20 + 40)
$$

*Solución.*
$0.075\, v_m = 8$, así que $v_m = 106.667\,\text{V}$ y

$$
I_N = 2.6667 - 2 = 0.6667\,\text{A},
\qquad
R_N = \frac{12 \cdot 60}{72} = 10\,\Omega
$$

*Verificación.*
La tensión de circuito abierto tiene que ser $I_N R_N = 6.667\,\text{V}$.
Con $a$ abierto, LCK en $m$ y en $a$:

$$
\begin{aligned}
\frac{v_m - 120}{20} + \frac{v_m - v_a}{40} &= 2 \\
\frac{v_a - v_m}{40} + \frac{v_a}{12} + 2 &= 0
\end{aligned}
$$

La solución es $v_m = 108.889\,\text{V}$ y $v_a = 6.667\,\text{V}$.
