*Planteo.*
Se piden los diagramas de Bode de $G(s) = (s + 1)/\big(s^2(s + 10)\big)$, con $s = j\omega$, descritos por sus asíntotas.

*Ecuaciones.*
Al sacar el 10 del denominador queda la forma estándar:

$$
G(j\omega) = \frac{0.1\,(1 + j\omega)}{(j\omega)^2\,(1 + j\omega/10)}
$$

$K = 0.1$ ($-20\,\text{dB}$), un polo doble en el origen ($-40$ dB/década y $-180^\circ$), un cero simple en 1 rad/s y un polo simple en 10 rad/s.

*Solución.*
Magnitud: $-40$ dB/década, por $-20\,\text{dB}$ en $\omega = 1$; entre 1 y 10 rad/s el cero la lleva a $-20$ dB/década, hasta $-40\,\text{dB}$ en 10 rad/s; desde allí, $-40$ dB/década ($-80\,\text{dB}$ en 100 rad/s).

Fase: $-180^\circ$ hasta 0.1 rad/s; $+45^\circ$/década entre 0.1 y 1 rad/s, hasta $-135^\circ$; constante entre 1 y 10 rad/s; $-45^\circ$/década entre 10 y 100 rad/s, de vuelta a $-180^\circ$.

*Verificación.*
$G$ es la función del problema 14.12 dividida por $j\omega$: su magnitud es la de aquélla menos $20\log_{10}\omega$ y su fase, $90^\circ$ menos.
Así, en $\omega = 1$ vale lo mismo que la otra, $-17.0329\,\text{dB}$, y en $\omega = 10$, $-22.9671 - 20 = -42.9671\,\text{dB}$; la fase exacta en las dos esquinas es $-50.7106^\circ - 90^\circ = -140.711^\circ$.
Casos límite: con $\omega \to 0$, $G \to 0.1/(j\omega)^2$, y con $\omega \to \infty$, $G \to 1/(j\omega)^2$: fase $-180^\circ$ en los dos extremos.
