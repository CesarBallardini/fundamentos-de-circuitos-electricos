*Planteo.*
En la figura 6.71, la fuente de 5 mA (flecha hacia arriba) está en paralelo con el resistor de 30 kΩ; del nodo superior sale el reactor de 2 mH (con $i$ hacia la derecha) hacia un nodo con el capacitor de 6 µF (con $v$, $+$ arriba) y el resistor de 20 kΩ hacia la línea inferior.
Se piden $i$ y $v$ en cd en estado permanente.

*Ecuaciones.*
En cd el reactor es un cortocircuito y el capacitor un circuito abierto: los dos nodos superiores quedan unidos y la fuente alimenta 30 kΩ en paralelo con 20 kΩ.

$$
v = 5\,\text{mA} \cdot \frac{30 \cdot 20}{30 + 20}\,\text{k}\Omega,
\qquad
i = \frac{v}{20\,\text{k}\Omega}
$$

*Solución.*
El paralelo vale 12 kΩ:

$$
v = 5 \times 10^{-3} \cdot 12 \times 10^{3} = 60\,\text{V},
\qquad
i = \frac{60}{20 \times 10^{3}} = 3\,\text{mA}
$$

*Verificación.*
El resistor de 30 kΩ lleva $60/30\,\text{k} = 2\,\text{mA}$, y $2 + 3 = 5\,\text{mA}$, la corriente de la fuente.
Por divisor de corriente, $i = 5 \cdot 30/(30 + 20) = 3\,\text{mA}$, igual que arriba; la netlist de la caja da los mismos valores.
