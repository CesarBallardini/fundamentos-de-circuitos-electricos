*Planteo.*
En la figura 13.87, la fuente $120\angle 0^\circ\,\text{V}$ ($+$ arriba) alimenta, por el capacitor de $-j4\,\Omega$, la bobina de $j5\,\Omega$ (punto arriba), que baja al nodo $m$; de $m$ sube la bobina de $j20\,\Omega$ (punto arriba) y $m$ va a la línea inferior por la impedancia de $4 + j6\,\Omega$.
Del borne superior de la bobina de $j20\,\Omega$, la bobina de $j2\,\Omega$ llega a la carga $\mathbf{Z}$, que baja a la línea inferior; el acoplamiento es $k = 0.5$.
Se pide el equivalente de Thevenin a la izquierda de $\mathbf{Z}$.

*Tensión de circuito abierto.*
La mutua es $\omega M = 0.5\sqrt{5 \cdot 20} = 5\,\Omega$.
Sin la carga, sólo circula la corriente $\mathbf{I}$ de la malla de la fuente, que baja por la bobina de $j5\,\Omega$ y entra por su punto:

$$
\mathbf{I} = \frac{120}{-j4 + j5 + 4 + j6} = \frac{120}{4 + j7} = 7.38462 - j12.9231\,\text{A}
$$

La bobina de $j20\,\Omega$ no lleva corriente: su tensión es la mutua, $j5\,\mathbf{I}$, con el $+$ en su punto, sobre la tensión de $m$; la de $j2\,\Omega$ no cae:

$$
\mathbf{V}_{Th} = (4 + j6)\,\mathbf{I} + j5\,\mathbf{I} = \frac{120(4 + j11)}{4 + j7} = 171.692 + j29.5385 = 174.215\angle 9.76177^\circ\,\text{V}
$$

*Impedancia de Thevenin.*
Con la fuente en cortocircuito, las dos bobinas tienen en común el nodo $m$ y los puntos en los extremos de afuera: su equivalente T tiene $j5 - j5 = 0$ hacia el capacitor, $j20 - j5 = j15\,\Omega$ hacia la bobina de $j2\,\Omega$ y $j5\,\Omega$ del nodo central a $m$.
Desde los bornes de la carga se ven $j2 + j15$ en serie con el paralelo del capacitor y de $j5 + 4 + j6$:

$$
\mathbf{Z}_{Th} = j17 + \frac{(-j4)(4 + j11)}{4 + j7} = j17 + 0.984615 - j5.72308 = 0.984615 + j11.2769 = 11.3198\angle 85.01^\circ\,\Omega
$$

*Verificación.*
Corriente de cortocircuito por mallas: con $\mathbf{Z}$ en cortocircuito, $\mathbf{I}_1$ en la malla de la fuente e $\mathbf{I}_2$ la que sube por la bobina de $j20\,\Omega$ (sale por su punto) cumplen

$$
(4 + j7)\,\mathbf{I}_1 - (4 + j11)\,\mathbf{I}_2 = 120,
\qquad
(4 + j11)\,\mathbf{I}_1 - (4 + j28)\,\mathbf{I}_2 = 0
$$

con $\mathbf{I}_2 = 3.91884 - j14.8829\,\text{A}$, igual a $\mathbf{V}_{Th}/\mathbf{Z}_{Th}$.
La netlist de la caja simula el circuito abierto y en cortocircuito y da los mismos $\mathbf{V}_{Th}$ y $\mathbf{Z}_{Th}$.
