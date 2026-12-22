*Planteo.*
La batería de 12 V tiene el $+$ en el conductor superior y el $-$ en el nodo de tierra $E$; el resistor de 6 kΩ baja del conductor superior hasta la base $B$, y el de 4 kΩ baja de $B$ hasta $E$.
A la izquierda de $B$ y $E$ sólo están la batería y ese divisor; el transistor, $R_L$ y $R_c$ quedan del otro lado.

*Ecuaciones.*
A circuito abierto (sin el transistor), $B$ es la salida del divisor; con la batería en cortocircuito, los dos resistores quedan en paralelo:

$$
V_{Th} = 12\,\frac{4}{6 + 4},
\qquad
R_{Th} = 6 \parallel 4
$$

*Solución.*

$$
V_{Th} = 4.8\,\text{V},
\qquad
R_{Th} = \frac{6 \cdot 4}{10} = 2.4\,\text{k}\Omega
$$

*Verificación.*
Con $B$ unido a $E$, el resistor de 4 kΩ queda anulado y la corriente de cortocircuito es $12/6 = 2\,\text{mA}$, igual a $V_{Th}/R_{Th} = 4.8/2.4$.
