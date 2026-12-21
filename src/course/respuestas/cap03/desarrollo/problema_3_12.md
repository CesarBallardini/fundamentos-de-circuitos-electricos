*Planteo.*
Con la línea inferior como referencia, la fuente de 30 V (terminal $+$ arriba) fija el nodo superior izquierdo en 30 V.
El resistor de 10 Ω llega al nodo $A$, del que baja el resistor de 2 Ω con $I_x$ hacia abajo; el resistor de 1 Ω une $A$ con el nodo $B$.
En $B$ la fuente dependiente $4I_x$ inyecta corriente desde tierra y el resistor de 5 Ω baja a tierra, con $V_o = v_B$.
La variable de control es $I_x = v_A/2$.

*Ecuaciones.*
LCK en $A$ y en $B$, con las corrientes de los resistores que salen de cada nodo:

$$
\begin{aligned}
\text{nodo } A\text{:}\quad & \frac{v_A - 30}{10} + \frac{v_A}{2} + \frac{v_A - v_B}{1} = 0 \\
\text{nodo } B\text{:}\quad & \frac{v_B - v_A}{1} + \frac{v_B}{5} = 4I_x = 2v_A
\end{aligned}
$$

*Solución.*
El nodo $B$ da $1.2\,v_B = 3v_A$, es decir $v_B = 2.5\,v_A$.
El nodo $A$, multiplicado por 10, queda $16v_A - 10v_B = 30$; con $v_B = 2.5\,v_A$ resulta $-9v_A = 30$:

$$
v_A = -3.333\,\text{V},
\qquad
V_o = v_B = -8.333\,\text{V}
$$

*Verificación.*
Con $I_x = -1.667\,\text{A}$, la fuente dependiente vale $-6.667\,\text{A}$.
Balance de potencia: la fuente de 30 V entrega $30 \cdot (30 + 3.333)/10 = 100\,\text{W}$ y la dependiente, $v_B \cdot 4I_x = (-8.333)(-6.667) = 55.56\,\text{W}$; en total, 155.6 W.
Los resistores absorben $33.33^2/10 + 3.333^2/2 + 5^2/1 + 8.333^2/5 = 111.1 + 5.556 + 25 + 13.89 = 155.6\,\text{W}$.
