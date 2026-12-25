*Planteo.*
En la figura 11.88, la fuente de 120 V rms y 60 Hz alimenta la carga $\mathbf{Z} = 10 + j12\,\Omega$; el capacitor $C$, dibujado con trazos, es el que se conecta en paralelo en el inciso c).
Se piden el factor de potencia, la potencia promedio y el capacitor que lleva el factor de potencia a la unidad.
La tensión es eficaz, como rotula la figura: $\mathbf{S} = V_{rms}^2/\mathbf{Z}^*$.

*Ecuaciones.*

$$
\text{fp} = \cos\theta_Z = \frac{R}{|\mathbf{Z}|},
\qquad
\mathbf{S} = \frac{V_{rms}^2}{\mathbf{Z}^*},
\qquad
C = \frac{Q}{\omega V_{rms}^2}
$$

El capacitor en paralelo no cambia la tensión de la carga ni su $P$; para fp unitario debe aportar toda la $Q$ de la carga, y $Q_C = \omega C V_{rms}^2$.
A 60 Hz, $\omega = 376.991\,\text{rad/s}$.

*Solución.*
a) $|\mathbf{Z}| = 15.6205\,\Omega$ y $\text{fp} = 10/15.6205 = 0.640184$, atrasado (carga inductiva).

b)

$$
\mathbf{S} = \frac{14400}{10 - j12} = 590.164 + j708.197\,\text{VA},
\qquad
P = 590.164\,\text{W}
$$

c)

$$
C = \frac{708.197}{376.991 \cdot 14400} = 130.455\,\mu\text{F}
$$

*Verificación.*
El capacitor tiene reactancia $1/(\omega C) = 20.3333\,\Omega$, y el conjunto vale $(10 + j12) \parallel (-j20.3333) = 24.4\,\Omega$, puramente resistivo: fp unitario.
La fuente sigue entregando $120^2/24.4 = 590.164\,\text{W}$, pero la corriente baja de $120/15.6205 = 7.68221\,\text{A}$ a $120/24.4 = 4.91803\,\text{A}$ rms.
También $P = I_{rms}^2 R = 7.68221^2 \cdot 10 = 590.164\,\text{W}$.
La netlist de la caja simula la carga y da el mismo fp y la misma $P$.
El apéndice G imprime en b) 295.1 W, la mitad, como si la tensión fuera de pico; la figura la rotula eficaz.
