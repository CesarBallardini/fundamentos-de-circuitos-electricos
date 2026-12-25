*Planteo.*
Una alimentación de 240 V rms a 60 Hz abastece una carga que toma 10 kW (parte resistiva), 15 kVAR capacitivos y 22 kVAR inductivos.
Se piden la potencia aparente, la corriente, los kVAR y la capacitancia que llevan el fp a 0.96 atrasado, y la corriente después de la corrección.

*Ecuaciones.*
Las potencias reactivas se suman con su signo (inductiva positiva, capacitiva negativa):

$$
\mathbf{S} = P + j(Q_{ind} - Q_{cap}),
\qquad
I_{rms} = \frac{|\mathbf{S}|}{V_{rms}},
\qquad
Q_C = Q - P\tan\theta_2,
\qquad
C = \frac{Q_C}{\omega V_{rms}^2}
$$

con $\theta_2 = \cos^{-1}0.96$ y $\omega = 376.991\,\text{rad/s}$.

*Solución.*
$\mathbf{S} = 10000 + j(22000 - 15000) = 10000 + j7000\,\text{VA}$.

a) $|\mathbf{S}| = 12206.6\,\text{VA}$.

b) $I_{rms} = 12206.6/240 = 50.8606\,\text{A}$.

c) $\tan\theta_2 = 0.28/0.96 = 0.291667$, así que la $Q$ final es $2916.67\,\text{VAR}$ y

$$
Q_C = 7000 - 2916.67 = 4083.33\,\text{VAR},
\qquad
C = \frac{4083.33}{376.991 \cdot 240^2} = 188.045\,\mu\text{F}
$$

d) $|\mathbf{S}| = 10000/0.96 = 10416.7\,\text{VA}$ e $I_{rms} = 10416.7/240 = 43.4028\,\text{A}$.

*Verificación.*
Con el capacitor, $\mathbf{S} = 10000 + j2916.67\,\text{VA}$ y $10000/\sqrt{10000^2 + 2916.67^2} = 0.96$, el fp pedido.
El capacitor toma $240 \cdot 376.991 \cdot 188.045\,\mu\text{F} = 17.0139\,\text{A}$, y $240 \cdot 17.0139 = 4083.33\,\text{VAR}$.
El fp antes de corregir era $10000/12206.6 = 0.819232$; la corrección reduce la corriente en un 14.7 %.
