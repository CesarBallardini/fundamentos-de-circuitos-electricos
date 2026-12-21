*Planteo.*
La referencia es la línea inferior y los nodos superiores son 1, 2 y 3.
De 1 bajan 4 Ω y de 3 bajan 8 Ω; los resistores de 2 Ω unen 1 con 2 y 2 con 3, y la fuente de 5 A inyecta corriente en 2 desde tierra.
La fuente de 10 V une 1 (terminal $-$) con 3 (terminal $+$) por arriba: $v_3 - v_1 = 10\,\text{V}$, y los nodos 1 y 3 forman un supernodo.

*Ecuaciones.*
LCK en el supernodo 1–3 y en el nodo 2, con las corrientes que salen:

$$
\begin{aligned}
\text{supernodo 1–3:}\quad & \frac{v_1}{4} + \frac{v_1 - v_2}{2} + \frac{v_3 - v_2}{2} + \frac{v_3}{8} = 0 \\
\text{nodo 2:}\quad & \frac{v_2 - v_1}{2} + \frac{v_2 - v_3}{2} = 5 \\
\text{restricción:}\quad & v_3 = v_1 + 10
\end{aligned}
$$

*Solución.*
El nodo 2 da $2v_2 = 10 + v_1 + v_3 = 2v_1 + 20$, es decir $v_2 = v_1 + 10$.
En el supernodo, los dos términos de los resistores de 2 Ω valen $-5$ y $0$, y queda $v_1/4 - 5 + (v_1 + 10)/8 = 0$; multiplicada por 8, $3v_1 = 30$:

$$
v_1 = 10\,\text{V},
\qquad
v_2 = 20\,\text{V},
\qquad
v_3 = 20\,\text{V}
$$

*Verificación.*
Los 5 A de la fuente van todos por el resistor de 2 Ω de la izquierda, $(20 - 10)/2 = 5\,\text{A}$, porque el de la derecha tiene 0 V.
En el nodo 1 bajan $10/4 = 2.5\,\text{A}$ por el resistor de 4 Ω y los otros 2.5 A pasan por la fuente de 10 V al nodo 3, de donde bajan por el de 8 Ω, $20/8 = 2.5\,\text{A}$.
Balance de potencia: la fuente de 5 A entrega $5 \cdot 20 = 100\,\text{W}$ y la de 10 V, recorrida de $-$ a $+$ por 2.5 A, entrega 25 W; los resistores absorben $10^2/4 + 10^2/2 + 0 + 20^2/8 = 25 + 50 + 50 = 125\,\text{W}$.
