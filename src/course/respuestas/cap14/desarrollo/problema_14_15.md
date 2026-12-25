*Planteo.*
Se piden los diagramas de Bode de magnitud y de fase de $H(s) = 40(s + 1)/\big((s + 2)(s + 10)\big)$, con $s = j\omega$, descritos por sus asíntotas.

*Ecuaciones.*
Al sacar el 2 y el 10 del denominador queda la forma estándar:

$$
H(j\omega) = \frac{2\,(1 + j\omega)}{(1 + j\omega/2)(1 + j\omega/10)}
$$

$K = 40/20 = 2$ ($6.0206\,\text{dB}$), un cero simple en 1 rad/s y dos polos simples, en 2 y en 10 rad/s.

*Solución.*
Magnitud: 6.0206 dB hasta 1 rad/s; $+20$ dB/década entre 1 y 2 rad/s, hasta $12.0412\,\text{dB}$; constante entre 2 y 10 rad/s; desde 10 rad/s, $-20$ dB/década ($-7.9588\,\text{dB}$ en 100 rad/s).

Fase, con las rectas de cada factor entre un décimo y diez veces su esquina: $0^\circ$ hasta 0.1 rad/s; $+45^\circ$/década entre 0.1 y 0.2 rad/s, hasta $13.5463^\circ$; constante entre 0.2 y 1 rad/s; $-45^\circ$/década entre 1 y 10 rad/s, hasta $-31.4537^\circ$; $-90^\circ$/década entre 10 y 20 rad/s, hasta $-58.5463^\circ$; $-45^\circ$/década entre 20 y 100 rad/s, hasta $-90^\circ$, que mantiene después.

*Verificación.*
Valores exactos en las esquinas: $8.01859\,\text{dB}$ y $12.7244^\circ$ en 1 rad/s; $9.82967\,\text{dB}$ y $7.12502^\circ$ en 2 rad/s; $8.90378\,\text{dB}$ y $-39.4007^\circ$ en 10 rad/s.
En 2 rad/s la curva queda 2.21 dB bajo la asíntota: $-3.01\,\text{dB}$ del polo de esa esquina, $-0.17\,\text{dB}$ del polo en 10 y $+0.97\,\text{dB}$ del cero, que una octava después de su esquina ya está sobre su recta.
Casos límite: $H(0) = 40/20 = 2$, con fase $0^\circ$; con $\omega \to \infty$, $H \to 40/(j\omega)$, fase $-90^\circ$, y $40/100 = 0.4$ en 100 rad/s, es decir $-7.9588\,\text{dB}$, el valor de la asíntota.
