*Planteo.*
En el esquema, un motor trifásico inductivo de 120 hp (1 hp = 746 W) a plena carga, con rendimiento del 95 % y fp 0.707 en atraso, está en paralelo con un calefactor balanceado de 80 kW con fp 1, a 480 V eficaces de línea.
Se pide la corriente de línea.

*Ecuaciones.*
La potencia de entrada del motor es la de salida dividida por el rendimiento, y su reactiva sale del factor de potencia; la corriente de línea sale de la potencia aparente total:

$$
P_m = \frac{120 \cdot 746}{0.95}, \qquad Q_m = P_m\tan(\arccos 0.707), \qquad I_L = \frac{|\mathbf{S}|}{\sqrt{3}\,V_L}
$$

*Solución.*
$P_m = 94231.6\,\text{W}$ y $Q_m = 94260\,\text{var}$; con el calefactor,

$$
\mathbf{S} = 174232 + j94260 = 198095\angle 28.4136^\circ\,\text{VA}, \qquad I_L = \frac{198095}{\sqrt{3} \cdot 480} = 238.271\,\text{A}
$$

*Verificación.*
Corrientes de cada carga como fasores, con $\mathbf{V}_{AN} = 277.128\angle 0^\circ\,\text{V}$: el motor toma $|\mathbf{S}_m|/(\sqrt{3} \cdot 480) = 160.315\,\text{A}$ con $\arccos 0.707 = 45.0086^\circ$ de atraso y el calefactor $96.225\,\text{A}$ en fase; su suma, $209.568 - j113.377\,\text{A}$, tiene módulo 238.271 A.
La suma aritmética, 256.54 A, sería la respuesta si las dos corrientes estuvieran en fase.
La respuesta impresa en el apéndice G, 183.42 A, no coincide: el motor toma 94.23 kW con fp 0.707 y, con el calefactor, $|\mathbf{S}| = 198.1\,\text{kVA}$ a 480 V.
