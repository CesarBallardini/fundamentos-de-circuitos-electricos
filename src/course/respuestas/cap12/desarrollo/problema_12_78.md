*Planteo.*
En el esquema, una carga trifásica inductiva en estrella toma 51 kW y 60 kVA a 440 V de línea y 60 Hz.
Se pide el capacitor $C$ que, en paralelo con cada impedancia de fase $\mathbf{Z}_Y$, lleva el factor de potencia a 0.95 en atraso.

*Ecuaciones.*
La potencia activa no cambia; la reactiva baja de $Q_1 = \sqrt{|\mathbf{S}|^2 - P^2}$ a $Q_2 = P\tan(\arccos 0.95)$.
Cada capacitor aporta un tercio de la diferencia con la tensión de fase $V_p = 440/\sqrt{3}$ aplicada:

$$
Q_C = \frac{Q_1 - Q_2}{3} = \omega CV_p^2 \quad \Rightarrow \quad C = \frac{Q_C}{\omega V_p^2}
$$

*Solución.*
$Q_1 = \sqrt{60000^2 - 51000^2} = 31607\,\text{var}$ y $Q_2 = 51000\tan 18.1949^\circ = 16762.9\,\text{var}$, así que

$$
Q_C = \frac{31607 - 16762.9}{3} = \frac{14844.1}{3} = 4948.02\,\text{var}
$$

Con $V_p = 254.034\,\text{V}$ y $\omega = 376.991\,\text{rad/s}$:

$$
C = \frac{4948.02}{376.991 \cdot 254.034^2} = 2.03384 \times 10^{-4}\,\text{F} = 203.384\,\mu\text{F}
$$

*Verificación.*
El capacitor hallado tiene $X_C = 1/(\omega C) = 13.0422\,\Omega$ y aporta $V_p^2/X_C = 4948.02\,\text{var}$ por fase; la reactiva queda en $31607 - 3 \cdot 4948.02 = 16762.9\,\text{var}$, $|\mathbf{S}| = 53684.2\,\text{VA}$ y $\text{fp} = 51000/53684.2 = 0.95$.
El factor de potencia original era $51/60 = 0.85$.
