*Planteo.*
En la figura 11.89, una fuente de 120 V rms a 60 Hz alimenta dos cargas en paralelo: la carga 1 toma 24 kW con fp 0.8 atrasado y la carga 2, 40 kW con fp 0.95 atrasado.
Se piden el factor de potencia del conjunto y el capacitor en paralelo que lo lleva a la unidad.

*Ecuaciones.*

$$
\mathbf{S} = \mathbf{S}_1 + \mathbf{S}_2,
\qquad
\text{fp} = \frac{P}{|\mathbf{S}|},
\qquad
C = \frac{Q}{\omega V_{rms}^2}
$$

con $Q_k = P_k\tan(\cos^{-1}\text{fp}_k)$ y $\omega = 376.991\,\text{rad/s}$; para fp unitario el capacitor aporta toda la $Q$.

*Solución.*
$\tan(\cos^{-1}0.8) = 0.75$ y $\tan(\cos^{-1}0.95) = 0.328684$, así que $\mathbf{S}_1 = 24000 + j18000\,\text{VA}$ y $\mathbf{S}_2 = 40000 + j13147.4\,\text{VA}$:

$$
\mathbf{S} = 64000 + j31147.4 = 71177\angle 25.9511^\circ\,\text{VA}
$$

a) $\text{fp} = 64000/71177 = 0.899167$, atrasado.

b)

$$
C = \frac{31147.4}{376.991 \cdot 120^2} = 5.73757\,\text{mF}
$$

*Verificación.*
El capacitor toma $120 \cdot 376.991 \cdot 5.73757 \times 10^{-3} = 259.561\,\text{A}$, y $120 \cdot 259.561 = 31147.4\,\text{VAR}$, la $Q$ de las cargas.
Con él la fuente entrega sólo los 64 kW, y la corriente de línea baja de $71177/120 = 593.141\,\text{A}$ a $64000/120 = 533.333\,\text{A}$ rms.
El fp del conjunto queda entre los de las dos cargas, 0.8 y 0.95.
