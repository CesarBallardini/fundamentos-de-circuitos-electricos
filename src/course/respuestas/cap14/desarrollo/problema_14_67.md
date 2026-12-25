*Planteo.*
Se pide diseñar un filtro activo pasabajas con ganancia 0.25 y frecuencia de esquina de 500 Hz.
Se usa un amplificador inversor (esquema propio): $R_i$ a la entrada y, en la realimentación, $R_f$ en paralelo con $C_f$.
Son dos condiciones para tres elementos: se elige $C_f = 0.1\,\mu\text{F}$; hay otros diseños válidos.

*Ecuaciones.*
El inversor da $\mathbf{H} = -\mathbf{Z}_f/\mathbf{Z}_i$, con $\mathbf{Z}_f = R_f \parallel 1/(sC_f)$:

$$
\mathbf{H}(s) = -\frac{R_f}{R_i}\,\frac{1}{1 + sR_fC_f},
\qquad
\omega_c = \frac{1}{R_fC_f},
\qquad
|\mathbf{H}(0)| = \frac{R_f}{R_i}
$$

*Solución.*
Con $\omega_c = 2\pi \cdot 500 = 3141.59\,\text{rad/s}$,

$$
R_f = \frac{1}{\omega_cC_f} = \frac{1}{3141.59 \cdot 10^{-7}} = 3183.10\,\Omega,
\qquad
R_i = \frac{R_f}{0.25} = 12732.4\,\Omega
$$

*Verificación.*
Caso límite: en cd el capacitor es un circuito abierto y queda el inversor resistivo, $\mathbf{H}(0) = -3183.10/12732.4 = -0.25$, de módulo 0.25.
En la esquina, $|\mathbf{H}(j3141.59)| = 0.25/|1 + j\,3141.59 \cdot 3183.10 \cdot 10^{-7}| = 0.25/|1 + j| = 0.176777 = 0.25/\sqrt{2}$, 3 dB por debajo; a frecuencia muy alta $C_f$ pone en cortocircuito la realimentación y $\mathbf{H} \to 0$.
