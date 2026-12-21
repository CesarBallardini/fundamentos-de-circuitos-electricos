*Planteo.*
La referencia es la línea inferior.
Se llama $A$ al nodo izquierdo, del que baja el resistor de 1 Ω, $M$ al nodo central, del que bajan 2 Ω, $B$ al nodo del resistor de 2 Ω de la derecha y $C$ al del resistor de 1 Ω del extremo derecho.
El resistor de 8 Ω une $A$ con $B$ por arriba, y su tensión es $V_o = v_A - v_B$; el de 4 Ω une $M$ con $B$.
La fuente de 4 A lleva corriente de $M$ a $A$, y la de 2 A, de $B$ a $C$.
En $C$ sólo están la fuente de 2 A y el resistor de 1 Ω, así que $v_C = 2 \cdot 1 = 2\,\text{V}$ y quedan tres incógnitas.

*Ecuaciones.*
LCK en $A$, $M$ y $B$, con las corrientes que salen:

$$
\begin{aligned}
\text{nodo } A\text{:}\quad & \frac{v_A}{1} + \frac{v_A - v_B}{8} = 4 \\
\text{nodo } M\text{:}\quad & \frac{v_M}{2} + \frac{v_M - v_B}{4} + 4 = 0 \\
\text{nodo } B\text{:}\quad & \frac{v_B - v_A}{8} + \frac{v_B - v_M}{4} + \frac{v_B}{2} + 2 = 0
\end{aligned}
$$

Multiplicadas por 8, 4 y 8:

$$
9v_A - v_B = 32,
\qquad
3v_M - v_B = -16,
\qquad
-v_A - 2v_M + 7v_B = -16
$$

*Solución.*
Con $v_A = (32 + v_B)/9$ y $v_M = (v_B - 16)/3$, la tercera ecuación multiplicada por 9 queda $-32 - v_B - 6v_B + 96 + 63v_B = -144$, es decir $56v_B = -208$:

$$
v_B = -\frac{26}{7} = -3.7143\,\text{V},
\qquad
v_A = \frac{22}{7} = 3.1429\,\text{V},
\qquad
v_M = -\frac{46}{7} = -6.5714\,\text{V}
$$

$$
V_o = v_A - v_B = \frac{48}{7} = 6.857\,\text{V}
$$

*Verificación.*
Balance de potencia.
La fuente de 4 A lleva su corriente de $-6.5714\,\text{V}$ a $3.1429\,\text{V}$ y entrega $4 \cdot 9.7143 = 38.857\,\text{W}$; la de 2 A, de $-3.7143\,\text{V}$ a 2 V, entrega $2 \cdot 5.7143 = 11.429\,\text{W}$: en total, 50.286 W.
Los resistores absorben $3.1429^2/1 + 6.8571^2/8 + 6.5714^2/2 + 2.8571^2/4 + 3.7143^2/2 + 2^2/1 = 9.8776 + 5.8776 + 21.592 + 2.0408 + 6.898 + 4 = 50.286\,\text{W}$.
