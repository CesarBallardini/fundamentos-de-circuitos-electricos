*Planteo.*
Se pide diseñar un filtro activo pasaaltas de primer orden con $\mathbf{H}(s) = -100s/(s + 10)$ y un capacitor de 1 µF.
Se usa un amplificador inversor (esquema propio): a la entrada, $R_i$ en serie con el capacitor de 1 µF, y en la realimentación, $R_f$.

*Ecuaciones.*
Con la entrada no inversora a tierra, el inversor da $\mathbf{H} = -\mathbf{Z}_f/\mathbf{Z}_i$, con $\mathbf{Z}_i = R_i + 1/(sC)$ y $\mathbf{Z}_f = R_f$:

$$
\mathbf{H}(s) = -\frac{R_f}{R_i + 1/(sC)} = -\frac{R_f}{R_i}\,\frac{s}{s + 1/(R_iC)}
$$

Al igualarla con la pedida, $1/(R_iC) = 10\,\text{rad/s}$ y $R_f/R_i = 100$.

*Solución.*

$$
R_i = \frac{1}{10 \cdot 10^{-6}} = 100\,\text{k}\Omega,
\qquad
R_f = 100\,R_i = 10\,\text{M}\Omega,
\qquad
C = 1\,\mu\text{F}
$$

*Verificación.*
Con los valores hallados, $\mathbf{H}(s) = -10^7/(10^5 + 10^6/s) = -100s/(s + 10)$, la función pedida.
En el corte, $\mathbf{H}(j10) = -50 - j50$, de módulo $70.7107 = 100/\sqrt{2}$; caso límite: a frecuencia muy alta el capacitor es un cortocircuito y queda el inversor resistivo, $-R_f/R_i = -100$; en cd es un circuito abierto y $\mathbf{H}(0) = 0$.
