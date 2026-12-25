*Planteo.*
La placa de un motor indica 220 V rms, 15 A rms, 60 Hz y 2700 W.
Se piden su factor de potencia (atrasado) y el capacitor en paralelo que lo lleva a la unidad.

*Ecuaciones.*

$$
\text{fp} = \frac{P}{V_{rms}I_{rms}},
\qquad
Q = \sqrt{(V_{rms}I_{rms})^2 - P^2},
\qquad
C = \frac{Q}{\omega V_{rms}^2}
$$

con $\omega = 376.991\,\text{rad/s}$; para fp unitario el capacitor aporta toda la $Q$ del motor.

*Solución.*
La potencia aparente es $220 \cdot 15 = 3300\,\text{VA}$:

$$
\text{fp} = \frac{2700}{3300} = 0.818182\ \text{(atrasado)},
\qquad
Q = \sqrt{3300^2 - 2700^2} = 1897.37\,\text{VAR}
$$

$$
C = \frac{1897.37}{376.991 \cdot 220^2} = 103.986\,\mu\text{F}
$$

*Verificación.*
El capacitor toma $1897.37/220 = 8.62439\,\text{A}$, en cuadratura con la tensión, que anula la parte reactiva de la corriente del motor.
Con él la línea lleva sólo $2700/220 = 12.2727\,\text{A}$, y $\sqrt{12.2727^2 + 8.62439^2} = 15\,\text{A}$, la corriente de placa.
El apéndice G imprime fp = 0.9775; corresponde $2700/(220 \cdot 15) = 0.8182$, y los 104 µF que imprime el mismo apéndice provienen de $Q = 1897\,\text{VAR}$, es decir, de ese mismo fp de 0.8182.
