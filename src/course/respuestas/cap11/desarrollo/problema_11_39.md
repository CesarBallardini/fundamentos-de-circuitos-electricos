*Planteo.*
Un motor de impedancia $\mathbf{Z}_L = 4.2 + j3.6\,\Omega$ se conecta a una fuente de 220 V y 60 Hz (esquema propio); la tensión se toma eficaz, como hace el libro desde la sección 11.4.
Se piden el factor de potencia, $P$ y $Q$ del motor, y el capacitor $C$ en paralelo que lleva el factor de potencia a la unidad.

*Ecuaciones.*
Con $\mathbf{V} = 220\angle 0^\circ\,\text{V}$ rms, el motor absorbe

$$
\mathbf{S} = \frac{V_{rms}^2}{\mathbf{Z}_L^*},
\qquad
\text{fp} = \cos\theta_Z = \frac{4.2}{|\mathbf{Z}_L|}
$$

El capacitor en paralelo no cambia la tensión del motor ni su $P$; para fp unitario debe aportar toda la potencia reactiva, $Q_C = Q$, y como $Q_C = \omega C V_{rms}^2$:

$$
C = \frac{Q}{\omega V_{rms}^2},
\qquad
\omega = 2\pi \cdot 60 = 376.991\,\text{rad/s}
$$

*Solución.*
a) Con $|\mathbf{Z}_L| = 5.53173\,\Omega$:

$$
\text{fp} = \frac{4.2}{5.53173} = 0.759257\ \text{(atrasado)},
\qquad
\mathbf{S} = \frac{48400}{4.2 - j3.6} = 6643.14 + j5694.12\,\text{VA}
$$

$P = 6643.14\,\text{W}$ y $Q = 5694.12\,\text{VAR}$; la corriente es $220/5.53173 = 39.7706\,\text{A}$ rms.

b)

$$
C = \frac{5694.12}{376.991 \cdot 220^2} = 312.069\,\mu\text{F}
$$

*Verificación.*
Con el capacitor, de reactancia $1/(\omega C) = 8.5\,\Omega$, la impedancia del conjunto es $(4.2 + j3.6) \parallel (-j8.5) = 7.28571\,\Omega$, puramente resistiva: el fp es 1, y la fuente entrega $220^2/7.28571 = 6643.14\,\text{W}$ con sólo $30.1961\,\text{A}$ rms.
La netlist de la caja simula el motor a 60 Hz y da el mismo fp, $P$ y $Q$.
