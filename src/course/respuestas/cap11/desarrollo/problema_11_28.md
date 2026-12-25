*Planteo.*
La tensión de la figura 11.59 sube linealmente de 0 a 8 V en los primeros 2 s, $v(t) = 4t\,\text{V}$, y vale 0 hasta los 5 s; el período es $T = 5\,\text{s}$.
Se piden su valor eficaz y la potencia promedio de un resistor de 2 Ω con esa tensión aplicada.

*Ecuaciones.*

$$
V_{rms}^2 = \frac{1}{5}\int_0^2 (4t)^2\,dt = \frac{16}{5} \cdot \frac{t^3}{3}\bigg|_0^2,
\qquad
P = \frac{V_{rms}^2}{R}
$$

*Solución.*

$$
V_{rms}^2 = \frac{16 \cdot 8}{15} = \frac{128}{15} = 8.53333\,\text{V}^2,
\qquad
V_{rms} = 2.92119\,\text{V}
$$

$$
P = \frac{8.53333}{2} = 4.26667\,\text{W}
$$

*Verificación.*
Una rampa de 0 a $V_p$ tiene, sobre su propio tramo, un valor cuadrático medio de $V_p^2/3 = 64/3\,\text{V}^2$; como ocupa 2 s de cada 5, $V_{rms}^2 = (2/5)(64/3) = 8.53333\,\text{V}^2$.
La potencia también resulta de promediar la instantánea, $v^2/R$: $\tfrac{1}{5}\int_0^2 16t^2/2\,dt = 4.26667\,\text{W}$.
