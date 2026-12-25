*Planteo.*
Se piden los diagramas de Bode de $G(s) = s/\big((s + 2)^2(s + 1)\big)$, con $s = j\omega$, descritos por sus asíntotas.

*Ecuaciones.*
Al sacar el $2^2 = 4$ del denominador queda la forma estándar:

$$
G(j\omega) = \frac{0.25\,j\omega}{(1 + j\omega)(1 + j\omega/2)^2}
$$

$K = 0.25$ ($-12.0412\,\text{dB}$), un cero en el origen ($+20$ dB/década y $+90^\circ$), un polo simple en 1 rad/s y un polo doble en 2 rad/s ($-40$ dB/década y $-90^\circ$/década entre 0.2 y 20 rad/s).

*Solución.*
Magnitud: $+20$ dB/década hasta 1 rad/s, donde vale $-12.0412\,\text{dB}$; el polo la aplana en ese valor entre 1 y 2 rad/s; desde 2 rad/s, $-40$ dB/década ($-40\,\text{dB}$ en 10 rad/s, $-80\,\text{dB}$ en 100 rad/s).

Fase: $+90^\circ$ hasta 0.1 rad/s; $-45^\circ$/década entre 0.1 y 0.2 rad/s, hasta $76.4537^\circ$; $-135^\circ$/década entre 0.2 y 10 rad/s (los tres polos), hasta $-152.907^\circ$; $-90^\circ$/década entre 10 y 20 rad/s, hasta $-180^\circ$, que mantiene después.

*Verificación.*
Valores exactos: $G(j1) = j/\big((1 + j)(2 + j)^2\big) = 0.14 - j0.02$, es decir $-16.9897\,\text{dB}$ y $-8.1301^\circ$; $G(j2) = j2/\big((1 + j2)(2 + j2)^2\big) = 0.05 - j0.1$, es decir $-19.0309\,\text{dB}$ y $-63.4349^\circ$, 6.99 dB bajo la asíntota (6.02 dB del polo doble y 0.97 dB del polo en 1).
En 10 rad/s la curva vale $-40.3839\,\text{dB}$, junto a la asíntota.
Casos límite: con $\omega \to 0$, $G \to j\omega/4$, fase $+90^\circ$; con $\omega \to \infty$, $G \to 1/(j\omega)^2$, fase $-180^\circ$ y $-80\,\text{dB}$ en 100 rad/s.
