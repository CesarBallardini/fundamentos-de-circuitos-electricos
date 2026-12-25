*Planteo.*
En la figura 14.91, un amplificador inversor lleva a la entrada $R_i$ en serie con $C_i$, y en la realimentación $R_f$ en paralelo con $C_f$; la entrada no inversora va a tierra.
Se pide su función de transferencia $\mathbf{V}_o/\mathbf{V}_i$, con los elementos literales, y el tipo de filtro.

*Ecuaciones.*
El inversor da $\mathbf{H} = -\mathbf{Z}_f/\mathbf{Z}_i$, con

$$
\mathbf{Z}_i = R_i + \frac{1}{sC_i} = \frac{1 + sR_iC_i}{sC_i},
\qquad
\mathbf{Z}_f = R_f \parallel \frac{1}{sC_f} = \frac{R_f}{1 + sR_fC_f}
$$

*Solución.*

$$
\mathbf{H}(s) = -\frac{sR_fC_i}{(1 + sR_fC_f)(1 + sR_iC_i)}
$$

Tiene un cero en el origen y dos polos reales, en $-1/(R_iC_i)$ y $-1/(R_fC_f)$: es un pasabanda.

*Verificación.*
Casos límite: en cd $C_i$ es un circuito abierto y no entra corriente, y a frecuencia muy alta $C_f$ pone en cortocircuito la realimentación; en los dos extremos $\mathbf{H} \to 0$.
Con datos supuestos, $R_i = 1\,\text{k}\Omega$, $C_i = 1\,\mu\text{F}$, $R_f = 10\,\text{k}\Omega$ y $C_f = 1\,\text{nF}$ (polos en $10^3$ y $10^5\,\text{rad/s}$), en $\omega = 10^4\,\text{rad/s}$ la fórmula da $\mathbf{H} = -9.90099$, el mismo valor que $-\mathbf{Z}_f/\mathbf{Z}_i$ calculado con las impedancias; entre los dos polos la ganancia se acerca a la del inversor resistivo, $-R_f/R_i = -10$.
