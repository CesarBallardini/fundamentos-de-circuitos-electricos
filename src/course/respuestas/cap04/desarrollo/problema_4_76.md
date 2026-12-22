*Planteo.*
Es el circuito de la figura 4.102 (problema 4.34): la fuente de 40 V (con el $+$ arriba) alimenta por el resistor de 10 Ω el nodo $m$, del que baja el resistor de 40 Ω al terminal $b$, y de $m$ salen hacia el terminal $a$ el resistor de 20 Ω y la fuente de 3 A, con la flecha hacia $a$.
El libro pide PSpice; se usa ngspice, y la simulación da $V_{Th}$ como la tensión de circuito abierto y $R_{Th} = v_{ca}/i_{cc}$.

*Ecuaciones.*
A circuito abierto, los 3 A vuelven de $a$ a $m$ por el resistor de 20 Ω, así que $v_a = v_m + 60$, y la LCK en $m$ queda $(v_m - 40)/10 + v_m/40 = 0$.
Con $a$ unido a $b$, la LCK en $m$ y la corriente del cortocircuito son

$$
\frac{v_m - 40}{10} + \frac{v_m}{40} + \frac{v_m}{20} + 3 = 0,
\qquad
i_{cc} = 3 + \frac{v_m}{20}
$$

*Solución.*
A circuito abierto $v_m = 32\,\text{V}$ y $v_{ca} = 92\,\text{V}$; en cortocircuito $0.175\,v_m = 1$, $v_m = 5.71429\,\text{V}$ e $i_{cc} = 3.28571\,\text{A}$:

$$
V_{Th} = 92\,\text{V},
\qquad
R_{Th} = \frac{92}{3.28571} = 28\,\Omega
$$

*Verificación con ngspice.*
La netlist de la caja tiene dos copias del circuito: la de terminales abiertos da $v(a) = 92\,\text{V}$, y la que inyecta 1 A en $a$ da $v(a) = 120\,\text{V}$, así que $R_{Th} = 120 - 92 = 28\,\Omega$, por otro camino que el cociente $v_{ca}/i_{cc}$.
