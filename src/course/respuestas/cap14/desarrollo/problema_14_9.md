*Planteo.*
La ganancia de tensión de una red en escalera es $\mathbf{H}(\omega) = 10/\big((1 + j\omega)(10 + j\omega)\big)$.
Se piden sus diagramas de Bode de magnitud y de fase, descritos por sus asíntotas.

*Ecuaciones.*
Al sacar el factor 10 del segundo paréntesis queda la forma estándar:

$$
\mathbf{H}(\omega) = \frac{1}{(1 + j\omega)(1 + j\omega/10)}
$$

$K = 1$ (0 dB), sin factores en el origen, y dos polos simples con esquinas en 1 y 10 rad/s.
Cada polo resta 20 dB/década a la magnitud desde su esquina, y a la fase $-45^\circ$/década entre un décimo y diez veces su esquina.

*Solución.*
Magnitud: 0 dB hasta 1 rad/s; desde allí, $-20$ dB/década, que llega a $-20\,\text{dB}$ en 10 rad/s; después, $-40$ dB/década ($-60\,\text{dB}$ en 100 rad/s).

Fase: $0^\circ$ hasta 0.1 rad/s; $-45^\circ$/década entre 0.1 y 1 rad/s (sólo el primer polo), hasta $-45^\circ$; $-90^\circ$/década entre 1 y 10 rad/s (los dos polos), hasta $-135^\circ$; $-45^\circ$/década entre 10 y 100 rad/s, hasta $-180^\circ$, valor que mantiene después.

*Verificación.*
Valores exactos en las esquinas: en $\omega = 1$, $|\mathbf{H}| = 1/(\sqrt{2}\,\sqrt{1.01})$, es decir $-3.05351\,\text{dB}$ (3 dB bajo la asíntota, más 0.04 dB del otro polo), con fase $-45^\circ - \arctan 0.1 = -50.7106^\circ$; en $\omega = 10$, $-23.0535\,\text{dB}$ contra los $-20\,\text{dB}$ de la asíntota, y $-129.289^\circ$ contra $-135^\circ$.
Casos límite: con $\omega \to 0$, $\mathbf{H} \to 1$ (0 dB y $0^\circ$); con $\omega \to \infty$, $\mathbf{H} \to 10/(j\omega)^2$, que cae 40 dB/década con fase $-180^\circ$.
