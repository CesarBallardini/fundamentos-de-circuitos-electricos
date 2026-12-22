*Planteo.*
En la figura 1.29 se llama $a$ al nodo superior izquierdo, $b$ al central y $c$ al derecho; la línea inferior es la referencia.
La fuente de 30 V ($p_1$) va de la referencia a $a$ con el terminal $+$ arriba, y de ella sale $I = 10\,\text{A}$ hacia el elemento $p_2$.
El elemento $p_2$ une $a$ con $b$ (10 V, $+$ en $a$) y lleva esos 10 A de $a$ a $b$; el elemento $p_3$ baja de $b$ a la referencia (20 V, $+$ arriba) con 14 A hacia abajo.
El elemento $p_4$ une $b$ con $c$ (8 V, $+$ en $b$), y sus 4 A van de $c$ a $b$; la fuente dependiente $p_5$, de valor $0.4I$, sube de la referencia a $c$ y tiene 12 V con el $+$ arriba.
Se pide la potencia absorbida por cada elemento, con la convención pasiva: $p = v\,i$ con la corriente que entra por el terminal $+$.

*Ecuaciones.*
Para cada elemento, con la corriente que entra por su terminal $+$ (negativa si entra por el $-$):

$$
p_k = v_k\,i_{k,\text{entra por }+}
$$

La fuente dependiente lleva $0.4I = 0.4 \cdot 10 = 4\,\text{A}$ hacia arriba, de modo que esa corriente sale por su terminal $+$.

*Solución.*

$$
\begin{aligned}
p_1 &= 30 \cdot (-10) = -300\,\text{W} && \text{(los 10 A salen por el } +\text{)} \\
p_2 &= 10 \cdot 10 = 100\,\text{W} \\
p_3 &= 20 \cdot 14 = 280\,\text{W} \\
p_4 &= 8 \cdot (-4) = -32\,\text{W} && \text{(los 4 A entran por el } -\text{)} \\
p_5 &= 12 \cdot (-4) = -48\,\text{W} && \text{(los 4 A salen por el } +\text{)}
\end{aligned}
$$

Entregan potencia la fuente de 30 V, el elemento $p_4$ y la fuente dependiente; la absorben $p_2$ y $p_3$.

*Verificación.*
Los datos de la figura son coherentes: en $b$ llegan $10 + 4 = 14\,\text{A}$, los que bajan por $p_3$; en la malla izquierda $30 = 10 + 20$, y en la derecha $20 = 8 + 12$.
Balance de potencia: $-300 + 100 + 280 - 32 - 48 = 0$; las fuentes y $p_4$ entregan $300 + 32 + 48 = 380\,\text{W}$, y $p_2$ y $p_3$ absorben $100 + 280 = 380\,\text{W}$.
La simulación de la pestaña SPICE de la caja de código, con $p_2$ y $p_4$ como fuentes de tensión, $p_3$ como fuente de 14 A y la fuente dependiente controlada por la corriente de $p_2$, da las mismas cinco potencias.
