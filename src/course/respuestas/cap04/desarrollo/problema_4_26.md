*Planteo.*
El cruce del conductor del resistor de 2 Ω con el horizontal no tiene salto, así que es una unión: el nodo izquierdo $L$ reúne la fuente de 6 A (que sube hacia $L$), el resistor de 2 Ω a tierra, el resistor de 5 Ω y la fuente de 3 A.
El resistor de 5 Ω y la fuente de 3 A, con la flecha hacia la derecha, van en paralelo de $L$ al nodo $M$.
De $M$ sale el resistor de 4 Ω, con $i_o$ hacia la derecha, hasta la fuente de 20 V, con el $+$ arriba.
Las dos fuentes de corriente con su resistor en paralelo pasan a fuentes de tensión en serie, y queda un único lazo.

*Ecuaciones.*
La fuente de 6 A con 2 Ω pasa a 12 V en serie con 2 Ω, con el $+$ hacia $L$; la de 3 A con 5 Ω, a 15 V en serie con 5 Ω, con el $+$ hacia $M$.
LTK en el lazo, en el sentido de $i_o$ (las dos fuentes nuevas empujan en ese sentido y la de 20 V se opone):

$$
12 + 15 - 20 = (2 + 5 + 4)\, i_o
$$

*Solución.*

$$
i_o = \frac{7}{11} = 0.6364\,\text{A}
$$

*Verificación.*
Por análisis nodal en el circuito original, LCK en $L$ (entran 6 A, salen 3 A) y en $M$ (entran 3 A):

$$
\begin{aligned}
\frac{v_L}{2} + \frac{v_L - v_M}{5} &= 6 - 3 \\
\frac{v_M - v_L}{5} + \frac{v_M - 20}{4} &= 3
\end{aligned}
$$

La solución es $v_L = 10.7273\,\text{V}$ y $v_M = 22.5455\,\text{V}$, así que $i_o = (22.5455 - 20)/4 = 0.6364\,\text{A}$.
Balance de potencia: la fuente de 6 A entrega $6 \cdot 10.7273 = 64.364\,\text{W}$ y la de 3 A $3 (22.5455 - 10.7273) = 35.455\,\text{W}$; la de 20 V absorbe $20 \cdot 0.6364 = 12.727\,\text{W}$ y los resistores $10.7273^2/2 + 11.8182^2/5 + 4 \cdot 0.6364^2 = 57.537 + 27.934 + 1.620 = 87.091\,\text{W}$, igual a $64.364 + 35.455 - 12.727$.
