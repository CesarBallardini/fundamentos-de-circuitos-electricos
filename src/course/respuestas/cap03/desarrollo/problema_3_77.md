*Planteo.*
Los nodos son $V_1$ y $V_2$ (nodos 1 y 2 de la lista de ngspice), con la línea inferior como referencia.
A $V_1$ entra la fuente de 5 A y baja el resistor de 2 Ω, por el que circula $i_x$; de $V_2$ bajan el resistor de 1 Ω y la fuente de 2 A, que saca corriente del nodo.
El resistor de 5 Ω une los dos nodos, y por arriba la fuente dependiente $2i_x$ lleva corriente de $V_1$ a $V_2$.
Como $i_x = V_1/2$, la fuente vale $2i_x = V_1$: en ngspice es una fuente de corriente controlada por tensión de 1 S, `Gx 1 2 1 0 1`.

*Ecuaciones.*
LCK en los dos nodos, con las corrientes que salen, que es lo que resuelve el análisis `.op`:

$$
\begin{aligned}
V_1\text{:}\quad & \frac{V_1}{2} + \frac{V_1 - V_2}{5} + V_1 = 5 \\
V_2\text{:}\quad & \frac{V_2 - V_1}{5} + \frac{V_2}{1} + 2 - V_1 = 0
\end{aligned}
$$

*Solución.*
La segunda ecuación queda $1.2\,(V_2 - V_1) = -2$, es decir $V_1 - V_2 = 5/3\,\text{V}$; con ella la primera da $1.5 V_1 + 1/3 = 5$:

$$
V_1 = \frac{28}{9} = 3.111\,\text{V},
\qquad
V_2 = \frac{28}{9} - \frac{15}{9} = \frac{13}{9} = 1.444\,\text{V}
$$

ngspice informa los mismos valores.

*Verificación.*
Con $i_x = 1.556\,\text{A}$, la fuente dependiente lleva $3.111\,\text{A}$ de $V_1$ a $V_2$; LCK en $V_2$: llegan $3.111 + (5/3)/5 = 3.444\,\text{A}$ y salen $1.444 + 2 = 3.444\,\text{A}$.
Balance de potencia: la fuente de 5 A entrega $5 \cdot 3.111 = 15.556\,\text{W}$; la de 2 A absorbe $2 \cdot 1.444 = 2.889\,\text{W}$ y la dependiente, que lleva su corriente de $V_1$ a $V_2$, absorbe $3.111 \cdot 1.667 = 5.185\,\text{W}$.
Los resistores absorben $4.840 + 0.556 + 2.086 = 7.481\,\text{W}$ (2, 5 y 1 Ω), y $15.556 - 2.889 - 5.185 = 7.481\,\text{W}$.
