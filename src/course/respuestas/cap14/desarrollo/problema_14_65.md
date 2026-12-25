*Planteo.*
En la figura 14.92, la entrada $v_i$ pasa por el capacitor $C$ en serie hasta la entrada no inversora, que tiene el resistor $R$ a tierra; el amplificador es un no inversor, con $R_f$ de la salida a la entrada inversora y $R_i$ de esa entrada a tierra.
Se pide demostrar que $\mathbf{H}(\omega) = (1 + R_f/R_i)\,j\omega RC/(1 + j\omega RC)$.

*Ecuaciones.*
La entrada no inversora no toma corriente, así que $C$ y $R$ forman un divisor sin carga:

$$
\mathbf{V}_+ = \frac{R}{R + 1/(j\omega C)}\,\mathbf{V}_i = \frac{j\omega RC}{1 + j\omega RC}\,\mathbf{V}_i
$$

y el no inversor amplifica esa tensión:

$$
\mathbf{V}_o = \left(1 + \frac{R_f}{R_i}\right)\mathbf{V}_+
$$

*Solución.*

$$
\mathbf{H}(\omega) = \frac{\mathbf{V}_o}{\mathbf{V}_i} = \left(1 + \frac{R_f}{R_i}\right)\frac{j\omega RC}{1 + j\omega RC}
$$

la expresión pedida: un pasaaltas de corte $1/(RC)$ y ganancia $1 + R_f/R_i$ en la banda de paso.

*Verificación.*
Casos límite: en cd el capacitor es un circuito abierto, $\mathbf{V}_+ = 0$ y $\mathbf{H}(0) = 0$; a frecuencia muy alta es un cortocircuito y queda el no inversor, $1 + R_f/R_i$.
Con datos supuestos, $R = 1\,\text{k}\Omega$, $C = 1\,\mu\text{F}$, $R_f = 3\,\text{k}\Omega$ y $R_i = 1\,\text{k}\Omega$, en $\omega = 1000\,\text{rad/s}$ el divisor da $\mathbf{V}_+/\mathbf{V}_i = 0.5 + j0.5$ y $\mathbf{H} = 4(0.5 + j0.5) = 2 + j2$, de módulo $2.82843 = 4/\sqrt{2}$, 3 dB bajo la ganancia de la banda de paso.
