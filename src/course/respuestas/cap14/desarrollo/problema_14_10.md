*Planteo.*
Se piden los diagramas de Bode de magnitud y de fase de $\mathbf{H}(j\omega) = 50/\big(j\omega(5 + j\omega)\big)$, descritos por sus asíntotas.

*Ecuaciones.*
Al sacar el factor 5 del paréntesis queda la forma estándar:

$$
\mathbf{H}(j\omega) = \frac{10}{j\omega\,(1 + j\omega/5)}
$$

$K = 10$ (20 dB), un polo en el origen y un polo simple con esquina en 5 rad/s.
El polo en el origen da una recta de $-20$ dB/década que pasa por $20\log_{10} K = 20\,\text{dB}$ en $\omega = 1$, y una fase constante de $-90^\circ$.

*Solución.*
Magnitud: $-20$ dB/década hasta 5 rad/s, donde vale $20 - 20\log_{10} 5 = 6.0206\,\text{dB}$; después, $-40$ dB/década ($-46.0206\,\text{dB}$ en 100 rad/s).

Fase: $-90^\circ$ hasta 0.5 rad/s; $-45^\circ$/década entre 0.5 y 50 rad/s, con $-135^\circ$ en la esquina; $-180^\circ$ desde 50 rad/s.

*Verificación.*
En la esquina, $\mathbf{H}(j5) = 10/\big(j5(1 + j)\big) = -1 - j1$: $|\mathbf{H}| = \sqrt{2}$, es decir $3.0103\,\text{dB}$, 3 dB bajo la asíntota, y fase $-135^\circ$ exacta, el valor de la recta.
Lejos de la esquina la asíntota coincide con la curva: en $\omega = 0.1$ la curva vale $39.9983\,\text{dB}$ contra 40 dB, y en $\omega = 100$, $-46.0314\,\text{dB}$ contra $-46.0206\,\text{dB}$.
Casos límite: con $\omega \to 0$, $\mathbf{H} \to 10/(j\omega)$, fase $-90^\circ$; con $\omega \to \infty$, $\mathbf{H} \to 50/(j\omega)^2$, fase $-180^\circ$.
