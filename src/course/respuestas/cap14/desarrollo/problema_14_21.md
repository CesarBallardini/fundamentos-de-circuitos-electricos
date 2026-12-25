*Planteo.*
Se pide el diagrama de magnitud de Bode de $H(s) = s(s + 20)/\big((s + 1)(s^2 + 60s + 400)\big)$, con $s = j\omega$, descrito por sus asíntotas.

*Ecuaciones.*
El factor $s^2 + 60s + 400$ tiene $\omega_n = 20\,\text{rad/s}$ y $\zeta = 60/(2 \cdot 20) = 1.5 > 1$: sus raíces son reales, $s = -30 \pm \sqrt{500}$, es decir $-7.63932$ y $-52.3607$, y se trata como dos polos simples.
Al sacar $20/(1 \cdot 400) = 0.05$ queda la forma estándar:

$$
H(j\omega) = \frac{0.05\,j\omega\,(1 + j\omega/20)}{(1 + j\omega)(1 + j\omega/7.63932)(1 + j\omega/52.3607)}
$$

$K = 0.05$ ($-26.0206\,\text{dB}$), un cero en el origen, un cero simple en 20 rad/s y polos simples en 1, 7.63932 y 52.3607 rad/s.

*Solución.*
Magnitud: $+20$ dB/década hasta 1 rad/s, donde vale $-26.0206\,\text{dB}$; constante entre 1 y 7.63932 rad/s; $-20$ dB/década entre 7.63932 y 20 rad/s, hasta $-26.0206 - 20\log_{10}(20/7.63932) = -34.3801\,\text{dB}$; constante entre 20 y 52.3607 rad/s, donde el cero compensa al polo; desde 52.3607 rad/s, $-20$ dB/década ($-40\,\text{dB}$ en 100 rad/s).

*Verificación.*
Valores exactos en las esquinas: $-29.0954\,\text{dB}$ en 1 rad/s, $-28.6047\,\text{dB}$ en 7.63932 rad/s, $-32.5636\,\text{dB}$ en 20 rad/s (1.82 dB sobre la asíntota: 3.01 dB del cero menos 0.59 dB de cada polo vecino) y $-36.892\,\text{dB}$ en 52.3607 rad/s.
Producto de las raíces: $7.63932 \cdot 52.3607 = 400$ y su suma, 60, los coeficientes del cuadrático.
Casos límite: con $\omega \to 0$, $H \to 0.05\,j\omega$; con $\omega \to \infty$, $H \to 1/(j\omega)$, que en 100 rad/s da $-40\,\text{dB}$, la última recta (la curva vale $-40.9076\,\text{dB}$).
