*Planteo.*
Una fuente de 110 V rms y 60 Hz alimenta una carga $\mathbf{Z}$ que toma una potencia aparente de 120 VA con fp 0.707 atrasado.
Se piden la potencia compleja, la corriente rms, la impedancia $\mathbf{Z}$ y, si $\mathbf{Z} = R + j\omega L$, los valores de $R$ y $L$.

*Ecuaciones.*
Con $\theta = \cos^{-1}0.707$, positivo por ser atrasado:

$$
\mathbf{S} = |\mathbf{S}|\angle\theta,
\qquad
I_{rms} = \frac{|\mathbf{S}|}{V_{rms}},
\qquad
\mathbf{Z} = \frac{V_{rms}^2}{\mathbf{S}^*},
\qquad
L = \frac{\operatorname{Im}\mathbf{Z}}{\omega}
$$

con $\omega = 2\pi \cdot 60 = 376.991\,\text{rad/s}$.

*Solución.*
a) $\theta = 45.0087^\circ$:

$$
\mathbf{S} = 120\angle 45.0087^\circ = 84.84 + j84.8656\,\text{VA}
$$

b) $I_{rms} = 120/110 = 1.09091\,\text{A}$.

c)

$$
\mathbf{Z} = \frac{110^2}{120\angle -45.0087^\circ} = 100.833\angle 45.0087^\circ = 71.2892 + j71.3107\,\Omega
$$

d) $R = 71.2892\,\Omega$ y $L = 71.3107/376.991 = 189.158\,\text{mH}$.

*Verificación.*
$|\mathbf{Z}| = V_{rms}/I_{rms} = 110/1.09091 = 100.833\,\Omega$, y la potencia promedio por el resistor es $I_{rms}^2R = 1.09091^2 \cdot 71.2892 = 84.84\,\text{W}$, la parte real de $\mathbf{S}$.
Como 0.707 es casi $1/\sqrt{2}$, la carga queda casi a $45^\circ$, con $R$ y $\omega L$ casi iguales.
