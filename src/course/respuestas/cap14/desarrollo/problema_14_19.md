*Planteo.*
Se piden los diagramas de Bode asintóticos de magnitud y de fase de $H(s) = 100s/\big((s + 10)(s + 20)(s + 40)\big)$, con $s = j\omega$.

*Ecuaciones.*
Al sacar $10 \cdot 20 \cdot 40 = 8000$ del denominador queda la forma estándar:

$$
H(j\omega) = \frac{0.0125\,j\omega}{(1 + j\omega/10)(1 + j\omega/20)(1 + j\omega/40)}
$$

$K = 100/8000 = 0.0125$ ($-38.0618\,\text{dB}$), un cero en el origen y tres polos simples, en 10, 20 y 40 rad/s.

*Solución.*
Magnitud: $+20$ dB/década, por $-38.0618\,\text{dB}$ en $\omega = 1$, hasta 10 rad/s, donde llega a $-18.0618\,\text{dB}$; constante entre 10 y 20 rad/s; $-20$ dB/década entre 20 y 40 rad/s, hasta $-24.0824\,\text{dB}$; desde 40 rad/s, $-40$ dB/década ($-40\,\text{dB}$ en 100 rad/s).

Fase, con la recta de cada polo entre un décimo y diez veces su esquina: $+90^\circ$ hasta 1 rad/s; $-45^\circ$/década entre 1 y 2 rad/s, hasta $76.4537^\circ$; $-90^\circ$/década entre 2 y 4 rad/s, hasta $49.3610^\circ$; $-135^\circ$/década entre 4 y 100 rad/s, hasta $-139.361^\circ$; $-90^\circ$/década entre 100 y 200 rad/s, hasta $-166.454^\circ$; $-45^\circ$/década entre 200 y 400 rad/s, hasta $-180^\circ$, que mantiene después.

*Verificación.*
En la esquina del medio, $H(j20) = 0.05 - j0.05$: $-23.0103\,\text{dB}$, 4.95 dB bajo la asíntota (3.01 dB de ese polo, 0.97 dB del de 10 rad/s y 0.97 dB del de 40 rad/s, cada uno a una octava), y fase $-45^\circ$.
En 10 rad/s la curva vale $-22.3045\,\text{dB}$ con $4.39871^\circ$, y en 40 rad/s, $-28.3251\,\text{dB}$ con $-94.3987^\circ$.
Casos límite: con $\omega \to 0$, $H \to 0.0125\,j\omega$, fase $+90^\circ$; con $\omega \to \infty$, $H \to 100/(j\omega)^2$, fase $-180^\circ$ y $-40\,\text{dB}$ en 100 rad/s, el valor de la asíntota.
