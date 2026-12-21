*Planteo.*
Es el circuito del problema 3.20, que se describe a ngspice con una línea por elemento; $v_1$, $v_2$ y $v_3$ son los nodos 1, 2 y 3, y la línea inferior es el nodo 0.
La fuente de 12 V va de $v_1$ ($+$) a $v_3$ ($-$), y la fuente dependiente $2i$, de $v_1$ ($+$) a $v_2$ ($-$).
$i$ es la corriente que baja por el resistor de 4 Ω de $v_3$, $i = v_3/4$, así que la fuente vale $2i = 0.5\,v_3$: en ngspice es una fuente de tensión controlada por tensión, `Ei 1 2 3 0 0.5`.
El resistor de 2 Ω une $v_2$ con $v_3$, y de cada nodo baja un resistor a tierra: 4 Ω, 1 Ω y 4 Ω.

*Ecuaciones.*
Las dos fuentes de tensión unen los tres nodos en un único supernodo; su LCK y las ecuaciones de las fuentes son

$$
\frac{v_1}{4} + \frac{v_2}{1} + \frac{v_3}{4} = 0,
\qquad
v_1 - v_3 = 12,
\qquad
v_1 - v_2 = 0.5\, v_3
$$

*Solución.*
Con $v_1 = v_3 + 12$ y $v_2 = v_1 - 0.5v_3 = 0.5v_3 + 12$, la LCK queda $v_3 + 15 = 0$:

$$
v_1 = -3\,\text{V},
\qquad
v_2 = 4.5\,\text{V},
\qquad
v_3 = -15\,\text{V}
$$

ngspice (análisis `.op`) informa los mismos valores.

*Verificación.*
Corrientes de rama: bajan $-0.75\,\text{A}$ por el resistor de $v_1$, $4.5\,\text{A}$ por el de $v_2$ e $i = -3.75\,\text{A}$ por el de $v_3$; por el de 2 Ω pasan $(4.5 + 15)/2 = 9.75\,\text{A}$ de $v_2$ a $v_3$.
LCK en $v_3$: llegan 9.75 A y bajan $-3.75\,\text{A}$, así que la fuente de 12 V lleva 13.5 A de $v_3$ a $v_1$; en $v_1$, la fuente dependiente lleva $13.5 + 0.75 = 14.25\,\text{A}$ hacia $v_2$, que reparte $4.5 + 9.75 = 14.25\,\text{A}$.
Balance de potencia: la fuente de 12 V entrega $12 \cdot 13.5 = 162\,\text{W}$ y la dependiente, con $v_1 - v_2 = -7.5\,\text{V}$, entrega $7.5 \cdot 14.25 = 106.875\,\text{W}$: en total, 268.875 W.
Los resistores absorben $2.25 + 20.25 + 190.125 + 56.25 = 268.875\,\text{W}$.
