*Planteo.*
Se pide diseñar un filtro activo pasaaltas con ganancia de alta frecuencia 5 y frecuencia de esquina de 200 Hz.
Se usa un amplificador inversor (esquema propio): a la entrada, $R_i$ en serie con $C_i$, y en la realimentación, $R_f$.
Son dos condiciones para tres elementos: se elige $C_i = 0.1\,\mu\text{F}$; hay otros diseños válidos.

*Ecuaciones.*
El inversor da $\mathbf{H} = -\mathbf{Z}_f/\mathbf{Z}_i$, con $\mathbf{Z}_i = R_i + 1/(sC_i)$ y $\mathbf{Z}_f = R_f$:

$$
\mathbf{H}(s) = -\frac{R_f}{R_i}\,\frac{sR_iC_i}{1 + sR_iC_i},
\qquad
\omega_c = \frac{1}{R_iC_i},
\qquad
|\mathbf{H}(\infty)| = \frac{R_f}{R_i}
$$

*Solución.*
Con $\omega_c = 2\pi \cdot 200 = 1256.64\,\text{rad/s}$,

$$
R_i = \frac{1}{\omega_cC_i} = \frac{1}{1256.64 \cdot 10^{-7}} = 7957.75\,\Omega,
\qquad
R_f = 5R_i = 39788.7\,\Omega
$$

*Verificación.*
Caso límite: a frecuencia muy alta $C_i$ es un cortocircuito y queda el inversor resistivo, $-R_f/R_i = -5$; en cd es un circuito abierto y $\mathbf{H}(0) = 0$.
En la esquina, con las impedancias, $-R_f/(R_i + 1/(j\omega_cC_i)) = -39788.7/(7957.75 - j7957.75) = -2.5 - j2.5$, de módulo $3.53553 = 5/\sqrt{2}$, 3 dB bajo la ganancia de alta frecuencia.
