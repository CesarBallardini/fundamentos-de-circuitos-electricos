*Planteo.*
Se piden los diagramas de Bode de magnitud y de fase de $H(s) = 10/\big(s(s^2 + s + 16)\big)$, con $s = j\omega$, descritos por sus asíntotas.

*Ecuaciones.*
El factor cuadrático $s^2 + s + 16$ tiene $\omega_n = \sqrt{16} = 4\,\text{rad/s}$ y $2\zeta\omega_n = 1$, es decir $\zeta = 0.125$: sus raíces son complejas y se tratan como un polo cuadrático.
Al sacar el 16 queda la forma estándar:

$$
H(j\omega) = \frac{0.625}{j\omega\left[1 + j\omega/16 + (j\omega/4)^2\right]}
$$

$K = 10/16 = 0.625$ ($-4.0824\,\text{dB}$), un polo en el origen y un polo cuadrático en 4 rad/s, que resta 40 dB/década desde $\omega_n$ y $-180^\circ$ en total, con la recta de $-90^\circ$/década entre 0.4 y 40 rad/s.

*Solución.*
Magnitud: $-20$ dB/década, por $-4.0824\,\text{dB}$ en $\omega = 1$, hasta 4 rad/s, donde vale $-4.0824 - 20\log_{10} 4 = -16.1236\,\text{dB}$; desde allí, $-60$ dB/década ($-76.1236\,\text{dB}$ en 40 rad/s).

Fase: $-90^\circ$ hasta 0.4 rad/s; $-90^\circ$/década entre 0.4 y 40 rad/s, con $-180^\circ$ en $\omega_n$; $-270^\circ$ desde 40 rad/s.

*Verificación.*
En $\omega = \omega_n = 4$ la parte real del cuadrático se anula: $H(j4) = 10/\big(j4(-16 + j4 + 16)\big) = 10/(-16) = -0.625$, es decir $-4.0824\,\text{dB}$ y $-180^\circ$, el valor de la recta de fase.
La magnitud exacta queda $20\log_{10}\big(1/(2\zeta)\big) = 20\log_{10} 4 = 12.0412\,\text{dB}$ sobre la asíntota: con $\zeta = 0.125$ la curva real tiene un pico cerca de 4 rad/s que las rectas no muestran.
Casos límite: con $\omega \to 0$, $H \to 0.625/(j\omega)$, fase $-90^\circ$; con $\omega \to \infty$, $H \to 10/(j\omega)^3$, fase $-270^\circ$, y en 100 rad/s la curva vale $-99.9865\,\text{dB}$ contra los $-100\,\text{dB}$ de la asíntota.
