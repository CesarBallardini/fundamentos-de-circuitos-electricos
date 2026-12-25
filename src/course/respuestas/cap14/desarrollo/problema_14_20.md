*Planteo.*
Se pide el diagrama de magnitud de Bode de $H(\omega) = 10j\omega/\big((j\omega + 1)(j\omega + 5)^2(j\omega + 40)\big)$, descrito por sus asíntotas.

*Ecuaciones.*
Al sacar $1 \cdot 5^2 \cdot 40 = 1000$ del denominador queda la forma estándar:

$$
H(\omega) = \frac{0.01\,j\omega}{(1 + j\omega)(1 + j\omega/5)^2(1 + j\omega/40)}
$$

$K = 0.01$ ($-40\,\text{dB}$), un cero en el origen, un polo simple en 1 rad/s, un polo doble en 5 rad/s ($-40$ dB/década) y un polo simple en 40 rad/s.

*Solución.*
Magnitud: $+20$ dB/década hasta 1 rad/s, donde vale $-40\,\text{dB}$; constante en $-40\,\text{dB}$ entre 1 y 5 rad/s; $-40$ dB/década entre 5 y 40 rad/s, hasta $-40 - 40\log_{10} 8 = -76.1236\,\text{dB}$; desde 40 rad/s, $-60$ dB/década ($-100\,\text{dB}$ en 100 rad/s).

*Verificación.*
Valores exactos en las esquinas: en 1 rad/s, $-43.3537\,\text{dB}$ (3.01 dB del polo de esa esquina y 0.34 dB del polo doble); en 5 rad/s, $-46.2583\,\text{dB}$ (6.02 dB del polo doble, 0.17 dB del polo en 1 rad/s y 0.07 dB del de 40 rad/s); en 40 rad/s, $-79.2713\,\text{dB}$.
Casos límite: con $\omega \to 0$, $H \to 0.01\,j\omega$, que en 0.1 rad/s da $-60\,\text{dB}$, la recta de $+20$ dB/década; con $\omega \to \infty$, $H \to 10/(j\omega)^3$, que en 100 rad/s da $-100\,\text{dB}$, la última recta (la curva vale $-100.667\,\text{dB}$).
