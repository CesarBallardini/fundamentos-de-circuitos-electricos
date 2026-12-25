*Planteo.*
En la figura 13.129, la fuente $12\angle 0^\circ\,\text{V}$ ($+$ arriba) alimenta, por un resistor de 8 kΩ, el primario de un transformador ideal $1:n$ con los dos puntos arriba, cuyo secundario tiene una carga de 30 kΩ.
Se pide la razón de vueltas que entrega la potencia máxima a la carga.

*Ecuaciones.*
La carga se ve desde el primario como $30\,\text{k}\Omega/n^2$, y la potencia es máxima cuando iguala a los 8 kΩ de la fuente:

$$
\frac{30\,000}{n^2} = 8000,
\qquad
P_{máx} = \frac{V^2}{4 \cdot 8000}
$$

*Solución.*

$$
n^2 = \frac{30}{8} = 3.75,
\qquad
n = 1.93649
$$

Con los 12 V tomados como eficaces (la figura no lo rotula), $P_{máx} = 144/32\,000 = 4.5\,\text{mW}$; con fasor de pico sería la mitad, 2.25 mW.

*Verificación.*
Con esa $n$, el primario lleva $12/16\,000 = 0.75\,\text{mA}$ y la reflejada recibe $0.75^2 \cdot 10^{-6} \cdot 8000 = 4.5\,\text{mW}$.
Del lado del secundario, $I_2 = I_1/n = 0.387298\,\text{mA}$ y $30\,000 \cdot (0.387298 \cdot 10^{-3})^2 = 4.5\,\text{mW}$, la misma potencia.
La netlist de la caja simula el circuito con $n = 1.93649$ y da la misma potencia máxima.
