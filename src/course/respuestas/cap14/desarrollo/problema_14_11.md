*Planteo.*
Se piden los diagramas de Bode de $\mathbf{H}(\omega) = (10 + j\omega)/\big(j\omega(2 + j\omega)\big)$, descritos por sus asíntotas.

*Ecuaciones.*
Al sacar el 10 del numerador y el 2 del denominador queda la forma estándar:

$$
\mathbf{H}(\omega) = \frac{5\,(1 + j\omega/10)}{j\omega\,(1 + j\omega/2)}
$$

$K = 5$ ($20\log_{10} 5 = 13.9794\,\text{dB}$), un polo en el origen, un polo simple en 2 rad/s y un cero simple en 10 rad/s.
El cero suma 20 dB/década desde su esquina, y $+45^\circ$/década entre 1 y 100 rad/s.

*Solución.*
Magnitud: $-20$ dB/década, por 13.9794 dB en $\omega = 1$, hasta 2 rad/s, donde vale $13.9794 - 6.0206 = 7.9588\,\text{dB}$; $-40$ dB/década entre 2 y 10 rad/s, hasta $7.9588 - 40\log_{10} 5 = -20\,\text{dB}$; desde 10 rad/s, $-20$ dB/década otra vez.

Fase: $-90^\circ$ hasta 0.2 rad/s; $-45^\circ$/década entre 0.2 y 1 rad/s, hasta $-90^\circ - 45^\circ\log_{10} 5 = -121.454^\circ$; constante entre 1 y 20 rad/s, donde el polo y el cero se compensan; $+45^\circ$/década entre 20 y 100 rad/s, de vuelta a $-90^\circ$, que mantiene después.

*Verificación.*
Valores exactos en las esquinas: en $\omega = 2$, $5.11883\,\text{dB}$, 2.84 dB bajo la asíntota (3.01 dB menos por el polo y 0.17 dB más por el cero); en $\omega = 10$, $-17.16\,\text{dB}$, 2.84 dB sobre la asíntota.
La fase exacta vale $-123.69^\circ$ en las dos esquinas, cerca de los $-121.454^\circ$ de la recta.
Casos límite: con $\omega \to 0$, $\mathbf{H} \to 5/(j\omega)$; con $\omega \to \infty$, $\mathbf{H} \to 1/(j\omega)$: las dos con fase $-90^\circ$, y la segunda pasa por 0 dB en 1 rad/s, la recta de $-20\,\text{dB}$ en 10 rad/s.
