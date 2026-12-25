*Planteo.*
Errata del enunciado: remite a la figura 14.76, que no tiene bobina ni capacitor; se toma la figura 14.79.
En ese tanque, la fuente de corriente alimenta la bobina de 40 mH en serie con el resistor de 50 Ω, y en paralelo con esa rama, el capacitor de 1 µF.
Se piden los factores de escala $K_m$ y $K_f$ que llevan la bobina a 1 H y el capacitor a 1 F, y el circuito escalado.

*Ecuaciones.*
El escalamiento en magnitud y en frecuencia cambia cada elemento así:

$$
R' = K_mR,
\qquad
L' = \frac{K_m}{K_f}L,
\qquad
C' = \frac{C}{K_mK_f}
$$

Con $L' = 1\,\text{H}$ y $C' = 1\,\text{F}$:

$$
\frac{K_m}{K_f} = \frac{1}{0.04} = 25,
\qquad
K_mK_f = 10^{-6}
$$

*Solución.*
El producto de las dos da $K_m^2 = 25 \times 10^{-6}$:

$$
K_m = 0.005,
\qquad
K_f = \frac{10^{-6}}{0.005} = 2 \times 10^{-4},
\qquad
R' = 0.005 \cdot 50 = 0.25\,\Omega
$$

El circuito escalado es la bobina de 1 H en serie con 0.25 Ω, en paralelo con el capacitor de 1 F.
Su resonancia (admitancia real) pasa a

$$
\omega_0' = \sqrt{\frac{1}{L'C'} - \frac{R'^2}{L'^2}} = \sqrt{1 - 0.0625} = 0.968246\,\text{rad/s}
$$

*Verificación.*
Con los factores hallados, $(0.005/0.0002) \cdot 0.04 = 1\,\text{H}$ y $10^{-6}/(0.005 \cdot 0.0002) = 1\,\text{F}$.
Por otro camino, la resonancia del tanque original, $\sqrt{1/(0.04 \cdot 10^{-6}) - (50/0.04)^2} = 4841.23\,\text{rad/s}$, multiplicada por $K_f$ da $0.968246\,\text{rad/s}$: el escalamiento en frecuencia mueve la respuesta a $\omega' = K_f\omega$.
La netlist de la caja simula el tanque escalado y da el mismo $\omega_0'$.
