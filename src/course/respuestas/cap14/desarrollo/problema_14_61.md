*Planteo.*
En la figura 14.90, dos filtros activos alimentados por $v_i$ llevan un seguidor de tensión (la salida unida a la entrada inversora) cuya entrada no inversora toma la tensión de un divisor RC: en a), $R$ en serie y $C$ a tierra; en b), $C$ en serie y $R$ a tierra.
Se pide la función de transferencia $\mathbf{H} = \mathbf{V}_o/\mathbf{V}_i$ de cada uno, con $R$ y $C$ literales.

*Ecuaciones.*
La entrada no inversora del amplificador ideal no toma corriente, así que el divisor RC no tiene carga, y el seguidor copia su tensión: $\mathbf{V}_o = \mathbf{V}_+$.
Con las impedancias $R$ y $1/(sC)$:

$$
\mathbf{V}_+^{(a)} = \frac{1/(sC)}{R + 1/(sC)}\,\mathbf{V}_i,
\qquad
\mathbf{V}_+^{(b)} = \frac{R}{R + 1/(sC)}\,\mathbf{V}_i
$$

*Solución.*

$$
\mathbf{H}_a(s) = \frac{1}{1 + sRC},
\qquad
\mathbf{H}_b(s) = \frac{sRC}{1 + sRC}
$$

a) es un pasabajas y b) un pasaaltas, los dos de ganancia 1 en su banda de paso y corte en $\omega_c = 1/(RC)$.

*Verificación.*
Casos límite: en a), $\mathbf{H}_a(0) = 1$ (el capacitor es un circuito abierto) y $\mathbf{H}_a \to 0$ a frecuencia muy alta (es un cortocircuito); en b), al revés, $\mathbf{H}_b(0) = 0$ y $\mathbf{H}_b \to 1$.
Con datos supuestos, $R = 1\,\text{k}\Omega$ y $C = 1\,\mu\text{F}$, el corte es $\omega_c = 1000\,\text{rad/s}$ y allí $|\mathbf{H}_a| = |\mathbf{H}_b| = 0.707107$; además $\mathbf{H}_a + \mathbf{H}_b = 1$ en toda frecuencia, porque las dos tensiones del divisor suman $\mathbf{V}_i$.
