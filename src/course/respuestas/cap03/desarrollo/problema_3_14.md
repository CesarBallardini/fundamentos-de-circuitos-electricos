*Planteo.*
Con la línea inferior como referencia, se llama $A$ al nodo izquierdo, $B$ al central (la tensión del resistor de 4 Ω es $v_o = v_B$) y $C$ al nodo derecho.
La rama izquierda sube desde tierra por la fuente de 40 V (terminal $+$ arriba) y el resistor de 1 Ω hasta $A$.
Entre $A$ y $B$ están el resistor de 2 Ω y, por arriba, la fuente de 5 A, que lleva corriente de $A$ a $B$.
El resistor de 8 Ω une $B$ con $C$, y la fuente de 20 V tiene el terminal $-$ en $C$ y el $+$ en tierra, así que $v_C = -20\,\text{V}$.

*Ecuaciones.*
LCK en $A$ y en $B$, con las corrientes que salen de cada nodo:

$$
\begin{aligned}
\text{nodo } A\text{:}\quad & \frac{v_A - 40}{1} + 5 + \frac{v_A - v_B}{2} = 0 \\
\text{nodo } B\text{:}\quad & \frac{v_B - v_A}{2} + \frac{v_B}{4} + \frac{v_B + 20}{8} = 5
\end{aligned}
$$

*Solución.*
Multiplicadas por 2 y por 8, las ecuaciones quedan

$$
3v_A - v_B = 70,
\qquad
-4v_A + 7v_B = 20
$$

De la primera, $v_B = 3v_A - 70$; en la segunda, $17v_A = 510$, así que $v_A = 30\,\text{V}$ y

$$
v_o = v_B = 20\,\text{V}
$$

*Verificación.*
Por el resistor de 1 Ω suben $(40 - 30)/1 = 10\,\text{A}$ hasta $A$; salen 5 A por la fuente y $(30 - 20)/2 = 5\,\text{A}$ por el resistor de 2 Ω.
En $B$ llegan esos 10 A y salen $20/4 = 5\,\text{A}$ por el resistor de 4 Ω y $(20 + 20)/8 = 5\,\text{A}$ por el de 8 Ω.
Balance de potencia: la fuente de 40 V entrega $40 \cdot 10 = 400\,\text{W}$ y la de 20 V, recorrida de $-$ a $+$ por 5 A, entrega $100\,\text{W}$; la fuente de 5 A, que lleva su corriente de 30 V a 20 V, absorbe $5 \cdot 10 = 50\,\text{W}$.
Los resistores absorben $10^2 + 2 \cdot 5^2 + 20^2/4 + 8 \cdot 5^2 = 100 + 50 + 100 + 200 = 450\,\text{W}$, y $450 + 50 = 500\,\text{W}$.
