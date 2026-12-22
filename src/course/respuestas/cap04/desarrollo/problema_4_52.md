*Planteo.*
A la izquierda, la fuente de 6 V (con el $+$ arriba) y el resistor de 3 kΩ llegan a un conductor que baja hasta la línea inferior; por él circula $I_o$ hacia abajo.
A la derecha, la fuente de corriente dependiente $20I_o$ baja desde el terminal $a$ hasta la línea inferior, que es el terminal $b$, y el resistor de 2 kΩ está en paralelo con ella.
Las dos mitades sólo comparten la línea inferior: la izquierda fija $I_o$ y la derecha forma el equivalente.

*Ecuaciones.*
El conductor pone el extremo derecho del resistor de 3 kΩ al potencial de la línea inferior:

$$
I_o = \frac{6}{3\,\text{k}\Omega}
$$

A circuito abierto, la corriente $20I_o$ que la fuente saca de $a$ sube por el resistor de 2 kΩ desde $b$, así que

$$
V_{Th} = v_a - v_b = -20I_o \cdot 2\,\text{k}\Omega
$$

Con la fuente de 6 V en cortocircuito, $I_o = 0$, la fuente dependiente queda abierta y desde $a$-$b$ sólo se ve el resistor de 2 kΩ.

*Solución.*

$$
I_o = 2\,\text{mA},
\qquad
V_{Th} = -20 \cdot 2\,\text{mA} \cdot 2\,\text{k}\Omega = -80\,\text{V},
\qquad
R_{Th} = 2\,\text{k}\Omega
$$

*Verificación.*
Con $a$ unido a $b$, el resistor de 2 kΩ queda anulado y los $20I_o = 40\,\text{mA}$ de la fuente circulan de $b$ a $a$ por el cortocircuito: la corriente de $a$ a $b$ es $-40\,\text{mA}$.
Coincide con $V_{Th}/R_{Th} = -80\,\text{V}/2\,\text{k}\Omega = -40\,\text{mA}$.
