*Planteo.*
Los nodos son $v_1$, $v_2$ y $v_3$, con la línea inferior como referencia; se trabaja en kΩ, mS, mA y V.
A $v_1$ entra la fuente de 20 mA y bajan a tierra 2 kΩ; a $v_2$ bajan otros 2 kΩ; a $v_3$ entra la fuente de 10 mA.
Los resistores de 4 kΩ unen $v_1$ con $v_2$ y $v_2$ con $v_3$, y el de 1 kΩ, por arriba, $v_1$ con $v_3$.
La fuente de 5 mA lleva corriente de $v_3$ hacia $v_2$: sale de $v_3$ y entra a $v_2$.
Todas las fuentes son de corriente e independientes, así que la matriz de conductancias es simétrica: en la diagonal, la suma de las conductancias de cada nodo; fuera, menos la conductancia común.

*Ecuaciones.*
Las conductancias son $1/2 = 0.5$, $1/4 = 0.25$ y $1/1 = 1\,\text{mS}$; el segundo miembro es la corriente de fuente que entra a cada nodo, $20$, $5$ y $10 - 5 = 5\,\text{mA}$:

$$
\begin{bmatrix}
1.75 & -0.25 & -1 \\
-0.25 & 1 & -0.25 \\
-1 & -0.25 & 1.25
\end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ v_3 \end{bmatrix}
=
\begin{bmatrix} 20 \\ 5 \\ 5 \end{bmatrix}
$$

con $1.75 = 0.5 + 0.25 + 1$, $1 = 0.25 + 0.5 + 0.25$ y $1.25 = 1 + 0.25$.

*Solución.*
El problema pide sólo las ecuaciones; resueltas, el determinante es $0.875$ y

$$
v_1 = \frac{255}{7} = 36.43\,\text{V},
\qquad
v_2 = \frac{165}{7} = 23.57\,\text{V},
\qquad
v_3 = \frac{265}{7} = 37.86\,\text{V}
$$

*Verificación.*
LCK en $v_3$ con las corrientes de rama: llegan 10 mA de la fuente; salen 5 mA por la fuente de 5 mA, $(v_3 - v_1)/1 = 10/7 = 1.4286\,\text{mA}$ hacia $v_1$ y $(v_3 - v_2)/4 = 25/7 = 3.5714\,\text{mA}$ hacia $v_2$, que suman 10 mA.
Balance de potencia (V · mA = mW): las fuentes de 20 mA y de 10 mA entregan $20 \cdot 36.43 + 10 \cdot 37.86 = 728.57 + 378.57 = 1107.14$; la de 5 mA lleva su corriente de $v_3$ a $v_2$, de mayor a menor tensión, y absorbe $5 \cdot 14.29 = 71.43$.
Los resistores absorben $v_1^2/2 + v_2^2/2 + (v_1 - v_2)^2/4 + (v_2 - v_3)^2/4 + (v_1 - v_3)^2 = 1035.71$, y $1107.14 - 71.43 = 1035.71\,\text{mW}$.
