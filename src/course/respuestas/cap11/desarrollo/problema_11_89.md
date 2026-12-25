*Planteo.*
La placa de un calefactor industrial indica 210 V, 60 Hz, 12 kVA y fp 0.78 atrasado.
Se piden su potencia aparente, su potencia compleja y su impedancia; la tensión de placa se toma eficaz.

*Ecuaciones.*

$$
\mathbf{S} = |\mathbf{S}|(\text{fp} + j\operatorname{sen}\theta),
\qquad
\mathbf{Z} = \frac{V_{rms}^2}{\mathbf{S}^*}
$$

con $\theta = \cos^{-1}0.78$, positivo por ser atrasado.

*Solución.*
a) $|\mathbf{S}| = 12000\,\text{VA}$ y, con $\operatorname{sen}\theta = 0.62578$:

$$
\mathbf{S} = 12000(0.78 + j0.62578) = 9360 + j7509.35 = 12000\angle 38.7394^\circ\,\text{VA}
$$

b)

$$
\mathbf{Z} = \frac{210^2}{12000\angle -38.7394^\circ} = 3.675\angle 38.7394^\circ = 2.8665 + j2.29974\,\Omega
$$

*Verificación.*
La corriente de placa es $12000/210 = 57.1429\,\text{A}$, y $I_{rms}^2\mathbf{Z} = 57.1429^2 \cdot 3.675\angle 38.7394^\circ = 12000\angle 38.7394^\circ\,\text{VA}$, la misma potencia compleja.
El módulo de la impedancia también sale de $V/I = 210/57.1429 = 3.675\,\Omega$, y su ángulo es el del fp, $\cos^{-1}0.78$.
