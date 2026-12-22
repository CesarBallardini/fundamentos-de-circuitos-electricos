*Planteo.*
Es el circuito de la figura 4.123 (problema 4.57): la fuente de 50 V (con el $+$ arriba) alimenta por el resistor de 3 Ω el nodo $m$, del que baja el de 6 Ω con $v_x = v_m$; de $m$ sale el de 2 Ω hacia $a$, la fuente $0.5v_x$ sube hasta $a$ y de $a$ baja el de 10 Ω.
La línea inferior es $b$.
El libro pide PSpice; se usa ngspice, con $V_{Th}$ de circuito abierto y $R_{Th} = v_{ca}/i_{cc}$.

*Ecuaciones.*
A circuito abierto, la LCK en $m$ y en $a$; en cortocircuito ($v_a = 0$), la LCK en $m$ y la corriente que llega al cortocircuito:

$$
\frac{50 - v_m}{3} = \frac{v_m}{6} + \frac{v_m - v_a}{2},
\qquad
\frac{v_m - v_a}{2} + 0.5v_m = \frac{v_a}{10}
$$

$$
\frac{50 - v_m}{3} = \frac{v_m}{6} + \frac{v_m}{2},
\qquad
i_{cc} = \frac{v_m}{2} + 0.5v_m
$$

*Solución.*
A circuito abierto, $v_a = 5v_m/3$ y $v_m = 100\,\text{V}$; en cortocircuito, $v_m = 16.6667\,\text{V}$ e $i_{cc} = 16.6667\,\text{A}$:

$$
V_{Th} = 166.667\,\text{V},
\qquad
R_{Th} = \frac{166.667}{16.6667} = 10\,\Omega
$$

*Verificación con ngspice.*
En la netlist de la caja, una fuente G inyecta $0.5\,v(m)$ en $a$.
La copia abierta da $v(a) = 166.667\,\text{V}$ y la que inyecta 1 A en $a$ da $176.667\,\text{V}$: el aumento, $10\,\Omega$, es $R_{Th}$.
