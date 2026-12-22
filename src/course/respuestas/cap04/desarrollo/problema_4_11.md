*Planteo.*
La fuente de 6 A sube por la izquierda hasta el nodo superior izquierdo $L$, del que baja el resistor de 40 Ω y sale el de 10 Ω hacia el nodo central $M$; $i_o$ circula de $L$ a $M$ por el de 10 Ω y $v_o$ es su tensión, con el $+$ en $L$.
En $M$ la fuente dependiente $4i_o$ inyecta corriente hacia arriba, y el resistor de 20 Ω va hasta la fuente de 30 V de la derecha, que tiene el $+$ abajo: el nodo de arriba de esa fuente está a $-30\,\text{V}$.
Por superposición se suman los aportes de las dos fuentes independientes; la dependiente queda encendida en los dos casos.

*Ecuaciones.*
En los dos casos $i_o = (v_L - v_M)/10$ y la LCK en $M$ es $i_o + 4i_o = (v_M - v_R)/20$, con $v_R$ la tensión del extremo derecho del resistor de 20 Ω, es decir

$$
v_M = 100\, i_o + v_R,
\qquad
v_L = v_M + 10\, i_o = 110\, i_o + v_R
$$

y la LCK en $L$ cierra el sistema: $I_s = v_L/40 + i_o$, con $I_s$ la corriente de la fuente de 6 A.

*Solución.*
Fuente de 6 A sola ($v_R = 0$): $6 = 110\, i_o/40 + i_o = 3.75\, i_o$, así que $i_o' = 1.6\,\text{A}$ y $v_o' = 10 \cdot 1.6 = 16\,\text{V}$.
Fuente de 30 V sola ($I_s = 0$, $v_R = -30\,\text{V}$): $0 = (110\, i_o - 30)/40 + i_o$, es decir $150\, i_o = 30$, $i_o'' = 0.2\,\text{A}$ y $v_o'' = 2\,\text{V}$.
La suma es

$$
i_o = 1.6 + 0.2 = 1.8\,\text{A},
\qquad
v_o = 16 + 2 = 18\,\text{V}
$$

*Verificación.*
Con las dos fuentes, $v_L = 110 \cdot 1.8 - 30 = 168\,\text{V}$ y $v_M = 100 \cdot 1.8 - 30 = 150\,\text{V}$; la LCK en $L$ da $168/40 + 1.8 = 4.2 + 1.8 = 6\,\text{A}$.
Balance de potencia: por el resistor de 20 Ω circulan $(150 + 30)/20 = 9\,\text{A}$ hacia la derecha, que entran por el $-$ de la fuente de 30 V; la fuente de 6 A entrega $168 \cdot 6 = 1008\,\text{W}$, la dependiente $150 \cdot 7.2 = 1080\,\text{W}$ y la de 30 V, $30 \cdot 9 = 270\,\text{W}$, en total 2358 W.
Los resistores absorben $168^2/40 + 10 \cdot 1.8^2 + 20 \cdot 9^2 = 705.6 + 32.4 + 1620 = 2358\,\text{W}$.
