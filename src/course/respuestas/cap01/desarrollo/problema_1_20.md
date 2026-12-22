*Planteo.*
En la figura 1.31 se llama $A$ al nodo superior izquierdo (terminal $+$ de la fuente de 30 V), $B$ al nodo central y $C$ al derecho; la línea inferior es la referencia.
El elemento de 12 V une $A$ con $B$ ($+$ en $A$) y lleva 6 A hacia $B$; el elemento $V_o$ baja de $B$ a la referencia ($+$ arriba) con 3 A.
De $B$ a $C$ van dos elementos de 28 V en paralelo ($+$ en $B$), por los que circulan $I_o = 2\,\text{A}$ y 1 A; la fuente dependiente $5I_o$ une $C$ con la referencia, con el $-$ en $C$, y por ella bajan 3 A.
Se pide $V_o$; la solución da también la tensión de $C$.

*Ecuaciones.*
LTK en la malla izquierda (fuente de 30 V, elemento de 12 V y $V_o$):

$$
-30 + 12 + V_o = 0
$$

La fuente dependiente fija la tensión de $C$ respecto de la referencia; como su $-$ está en $C$:

$$
v_C = -5I_o
$$

*Solución.*

$$
V_o = 30 - 12 = 18\,\text{V}, \qquad v_C = -5 \cdot 2 = -10\,\text{V}
$$

*Verificación.*
LTK por el otro camino de $B$ a $C$: $v_C = V_o - 28 = 18 - 28 = -10\,\text{V}$, el mismo valor que fija la fuente dependiente.
LCK en $B$: llegan 6 A y salen $3 + 1 + 2 = 6\,\text{A}$; en $C$ llegan $2 + 1 = 3\,\text{A}$, los que bajan por la fuente dependiente.
Balance de potencia: la fuente de 30 V entrega $30 \cdot 6 = 180\,\text{W}$, y la fuente dependiente, con 10 V entre sus terminales y los 3 A que entran por su $-$, entrega $10 \cdot 3 = 30\,\text{W}$.
Los demás elementos absorben $12 \cdot 6 + 18 \cdot 3 + 28 \cdot 2 + 28 \cdot 1 = 72 + 54 + 56 + 28 = 210\,\text{W}$, igual a $180 + 30$.
La simulación de la pestaña SPICE de la caja de código da los mismos $V_o$ y $v_C$.
