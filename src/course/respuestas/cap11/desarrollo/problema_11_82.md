*Planteo.*
Una fuente de 240 V rms a 60 Hz alimenta, en paralelo, un calefactor de 5 kW y un motor de inducción de 30 kVA con factor de potencia 0.82 (esquema propio); el fp del motor se toma atrasado, como el de todo motor de inducción.
Se piden la potencia aparente y la reactiva del sistema, los kVAR del capacitor que llevan el fp a 0.9 atrasado y la capacitancia.

*Ecuaciones.*

$$
\mathbf{S} = P_{cal} + |\mathbf{S}_m|(\text{fp}_m + j\operatorname{sen}\theta_m),
\qquad
Q_C = Q - P\tan\theta_2,
\qquad
C = \frac{Q_C}{\omega V_{rms}^2}
$$

con $\theta_m = \cos^{-1}0.82$, $\theta_2 = \cos^{-1}0.9$ y $\omega = 376.991\,\text{rad/s}$.

*Solución.*
$\operatorname{sen}\theta_m = 0.572364$, así que el motor toma $24600 + j17170.9\,\text{VA}$ y

$$
\mathbf{S} = 29600 + j17170.9 = 34219.9\angle 30.1179^\circ\,\text{VA}
$$

a) $|\mathbf{S}| = 34219.9\,\text{VA}$.

b) $Q = 17170.9\,\text{VAR}$.

c) Con $\tan\theta_2 = 0.484322$, la $Q$ final es $29600 \cdot 0.484322 = 14335.9\,\text{VAR}$:

$$
Q_C = 17170.9 - 14335.9 = 2834.97\,\text{VAR}
$$

d)

$$
C = \frac{2834.97}{376.991 \cdot 240^2} = 130.555\,\mu\text{F}
$$

*Verificación.*
Con el capacitor, $\mathbf{S} = 29600 + j14335.9 = 32888.9\angle 25.8419^\circ\,\text{VA}$ y $29600/32888.9 = 0.9$, el fp pedido.
El fp antes de corregir era $29600/34219.9 = 0.864994$, entre el del calefactor (1) y el del motor (0.82).
La corriente de línea baja de $34219.9/240 = 142.583\,\text{A}$ a $32888.9/240 = 137.037\,\text{A}$ rms.
