*Planteo.*
Se piden los diagramas de Bode de magnitud y de fase de $T(s) = (s + 1)/\big(s(s + 10)\big)$, con $s = j\omega$, descritos por sus asíntotas.

*Ecuaciones.*
Al sacar el 10 del denominador queda la forma estándar:

$$
T(j\omega) = \frac{0.1\,(1 + j\omega)}{j\omega\,(1 + j\omega/10)}
$$

$K = 0.1$ ($-20\,\text{dB}$), un polo en el origen, un cero simple en 1 rad/s y un polo simple en 10 rad/s.

*Solución.*
Magnitud: $-20$ dB/década, por $-20\,\text{dB}$ en $\omega = 1$; el cero la aplana, y queda en $-20\,\text{dB}$ entre 1 y 10 rad/s; desde 10 rad/s, $-20$ dB/década otra vez ($-40\,\text{dB}$ en 100 rad/s).

Fase: $-90^\circ$ hasta 0.1 rad/s; $+45^\circ$/década entre 0.1 y 1 rad/s, hasta $-45^\circ$; constante en $-45^\circ$ entre 1 y 10 rad/s, donde el cero sube y el polo baja; $-45^\circ$/década entre 10 y 100 rad/s, de vuelta a $-90^\circ$.

*Verificación.*
Valores exactos en las esquinas: en $\omega = 1$, $-17.0329\,\text{dB}$ (3 dB sobre la asíntota por el cero, menos 0.04 dB del polo); en $\omega = 10$, $-22.9671\,\text{dB}$, simétrico respecto de la asíntota.
La fase exacta vale $-90^\circ + 45^\circ - \arctan 0.1 = -50.7106^\circ$ en $\omega = 1$, y lo mismo en $\omega = 10$, cerca de los $-45^\circ$ de la recta.
Casos límite: con $\omega \to 0$, $T \to 0.1/(j\omega)$, y con $\omega \to \infty$, $T \to 1/(j\omega)$: fase $-90^\circ$ en los dos extremos.
