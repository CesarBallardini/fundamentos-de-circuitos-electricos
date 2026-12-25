*Planteo.*
Se piden los diagramas de Bode de $\mathbf{H}(\omega) = 50(j\omega + 1)/\big(j\omega(-\omega^2 + j10\omega + 25)\big)$, descritos por sus asíntotas.

*Ecuaciones.*
El factor cuadrático es $(j\omega)^2 + 10\,j\omega + 25 = (j\omega + 5)^2$: con $\omega_n = 5\,\text{rad/s}$ y $\zeta = 10/(2 \cdot 5) = 1$, es un polo doble real en 5 rad/s.
Al sacar el 25 queda la forma estándar:

$$
\mathbf{H}(\omega) = \frac{2\,(1 + j\omega)}{j\omega\,(1 + j\omega/5)^2}
$$

$K = 50/25 = 2$ ($6.0206\,\text{dB}$), un polo en el origen, un cero simple en 1 rad/s y un polo doble en 5 rad/s, que resta 40 dB/década y $-90^\circ$/década entre 0.5 y 50 rad/s.

*Solución.*
Magnitud: $-20$ dB/década, por 6.0206 dB en $\omega = 1$; el cero la aplana en 6.0206 dB entre 1 y 5 rad/s; desde 5 rad/s, $-40$ dB/década ($-6.0206\,\text{dB}$ en 10 rad/s, $-46.0206\,\text{dB}$ en 100 rad/s).

Fase: $-90^\circ$ hasta 0.1 rad/s; $+45^\circ$/década entre 0.1 y 0.5 rad/s (sólo el cero), hasta $-58.5463^\circ$; $-45^\circ$/década entre 0.5 y 10 rad/s (el cero y el polo doble), hasta $-117.093^\circ$; $-90^\circ$/década entre 10 y 50 rad/s, hasta $-180^\circ$, que mantiene después.

*Verificación.*
En la esquina del polo doble, $\mathbf{H}(j5) = 50(1 + j5)/\big(j5\,(5 + j5)^2\big) = 50(1 + j5)/(-250) = -0.2 - j1$: $0.170333\,\text{dB}$, 6.02 dB bajo la asíntota (el doble de los 3 dB de un polo simple) más los 0.17 dB que el cero suma sobre su recta, con fase $-101.31^\circ$.
En $\omega = 1$ la curva vale $8.69023\,\text{dB}$ y $-67.6199^\circ$, y en $\omega = 100$, $-46.0419\,\text{dB}$, junto a la asíntota.
Casos límite: con $\omega \to 0$, $\mathbf{H} \to 2/(j\omega)$, fase $-90^\circ$; con $\omega \to \infty$, $\mathbf{H} \to 50/(j\omega)^2$, fase $-180^\circ$.
