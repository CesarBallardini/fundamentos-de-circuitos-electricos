*Planteo.*
Una carga de 880 VA con factor de potencia 0.8 atrasado está conectada a 220 V rms y 50 Hz.
Se pide el capacitor en paralelo que lleva su factor de potencia a la unidad.

*Ecuaciones.*
El capacitor no cambia la potencia promedio y debe aportar toda la potencia reactiva de la carga:

$$
Q = |\mathbf{S}|\operatorname{sen}\theta,
\qquad
Q_C = Q = \omega C V_{rms}^2
\quad\Rightarrow\quad
C = \frac{Q}{\omega V_{rms}^2}
$$

con $\theta = \cos^{-1}0.8$ y $\omega = 2\pi \cdot 50 = 314.159\,\text{rad/s}$.

*Solución.*
$\operatorname{sen}\theta = 0.6$, así que $P = 704\,\text{W}$ y $Q = 880 \cdot 0.6 = 528\,\text{VAR}$:

$$
C = \frac{528}{314.159 \cdot 220^2} = 34.7247\,\mu\text{F}
$$

*Verificación.*
El capacitor tiene reactancia $1/(\omega C) = 91.6667\,\Omega$ y toma $220/91.6667 = 2.4\,\text{A}$, con $Q_C = 220 \cdot 2.4 = 528\,\text{VAR}$, la $Q$ de la carga.
Con el capacitor, la fuente entrega sólo $704\,\text{W}$, y la corriente de línea baja de $880/220 = 4\,\text{A}$ a $704/220 = 3.2\,\text{A}$ rms.
