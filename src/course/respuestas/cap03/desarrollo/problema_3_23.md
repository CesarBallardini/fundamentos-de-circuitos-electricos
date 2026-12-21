*Planteo.*
La referencia es la línea inferior y la fuente de 30 V (terminal $+$ arriba) fija el nodo superior izquierdo en 30 V.
El resistor de 1 Ω llega al nodo $A$, del que baja el resistor de 2 Ω con la tensión $V_o = v_A$; el de 4 Ω une $A$ con el nodo $B$.
La fuente dependiente $2V_o$ une $B$ (terminal $+$) con el nodo $C$ (terminal $-$); de $C$ baja el resistor de 16 Ω y la fuente de 3 A inyecta corriente en $C$ desde tierra.
Los nodos $B$ y $C$ forman un supernodo con $v_B - v_C = 2V_o$.

*Ecuaciones.*
LCK en $A$ y en el supernodo $B$–$C$, con las corrientes que salen:

$$
\begin{aligned}
\text{nodo } A\text{:}\quad & \frac{v_A - 30}{1} + \frac{v_A}{2} + \frac{v_A - v_B}{4} = 0 \\
\text{supernodo } B\text{–}C\text{:}\quad & \frac{v_B - v_A}{4} + \frac{v_C}{16} = 3 \\
\text{restricción:}\quad & v_B = v_C + 2v_A
\end{aligned}
$$

*Solución.*
Al reemplazar $v_B$, las dos LCK quedan en $v_A$ y $v_C$:

$$
\begin{bmatrix} 1.25 & -0.25 \\ 0.25 & 0.3125 \end{bmatrix}
\begin{bmatrix} v_A \\ v_C \end{bmatrix}
=
\begin{bmatrix} 30 \\ 3 \end{bmatrix}
$$

El determinante es $1.25 \cdot 0.3125 + 0.25 \cdot 0.25 = 0.453125 = 29/64$, y por Cramer

$$
V_o = v_A = \frac{30 \cdot 0.3125 + 0.25 \cdot 3}{0.453125} = \frac{648}{29} = 22.34\,\text{V},
\qquad
v_C = \frac{1.25 \cdot 3 - 30 \cdot 0.25}{0.453125} = -\frac{240}{29} = -8.2759\,\text{V}
$$

y $v_B = v_C + 2v_A = 36.414\,\text{V}$.

*Verificación.*
Por el resistor de 1 Ω llegan a $A$ $30 - 22.345 = 7.655\,\text{A}$ y por el de 4 Ω, $(36.414 - 22.345)/4 = 3.517\,\text{A}$; bajan por el de 2 Ω $22.345/2 = 11.172\,\text{A}$, la suma de las dos.
En el supernodo entran los 3 A de la fuente; salen 3.517 A hacia $A$ y $-8.2759/16 = -0.5172\,\text{A}$ por el resistor de 16 Ω: $3.517 - 0.517 = 3$.
Balance de potencia: la fuente de 30 V entrega $30 \cdot 7.655 = 229.66\,\text{W}$ y la dependiente, recorrida de $-$ a $+$ por 3.517 A, entrega $44.690 \cdot 3.5172 = 157.18\,\text{W}$; la de 3 A entrega $3 v_C = -24.83\,\text{W}$, es decir, absorbe 24.83 W.
La potencia neta, $229.66 + 157.18 - 24.83 = 362.01\,\text{W}$, es la que absorben los resistores: $7.655^2 + 22.345^2/2 + 4 \cdot 3.5172^2 + 8.2759^2/16 = 58.60 + 249.65 + 49.48 + 4.28 = 362.01\,\text{W}$.
