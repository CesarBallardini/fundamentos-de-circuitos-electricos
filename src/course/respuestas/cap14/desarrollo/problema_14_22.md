*Planteo.*
La figura 14.74 es un diagrama de magnitud de Bode por asíntotas: 20 dB hasta 2 rad/s, una subida hasta 40 dB en 20 rad/s, un tramo plano hasta 100 rad/s y, desde allí, una bajada rotulada $-20$ dB/década.
Se pide la función de transferencia $\mathbf{H}(\omega)$.

*Ecuaciones.*
Cada cambio de pendiente es una esquina: $+20$ dB/década, un cero simple; $-20$ dB/década, un polo simple.
El nivel de baja frecuencia da $K$: $20\log_{10} K = 20\,\text{dB}$, $K = 10$.
La subida va de 20 a 40 dB en una década (de 2 a 20 rad/s): su pendiente es $+20$ dB/década.

*Solución.*
Cero en 2 rad/s (la pendiente pasa de 0 a $+20$), polo en 20 rad/s (vuelve a 0) y polo en 100 rad/s (pasa a $-20$):

$$
\mathbf{H}(\omega) = \frac{10\,(1 + j\omega/2)}{(1 + j\omega/20)(1 + j\omega/100)} = \frac{10^4\,(j\omega + 2)}{(j\omega + 20)(j\omega + 100)}
$$

*Verificación.*
Asíntotas de la función hallada: en cd, $\mathbf{H} = 10^4 \cdot 2/(20 \cdot 100) = 10$, 20 dB; en el tramo medio, $10 \cdot (\omega/2)$ con $\omega = 20$ da 100, 40 dB; a frecuencia muy alta, $\mathbf{H} \to 10^4/(j\omega)$, que en 1000 rad/s da 20 dB, la recta de $-20$ dB/década que parte de 40 dB en 100 rad/s.
La curva exacta se aparta unos 3 dB de las rectas en las esquinas: $22.9653\,\text{dB}$ en 2 rad/s, sobre los 20 dB por el cero, y $36.8626\,\text{dB}$ en 20 rad/s y $36.8211\,\text{dB}$ en 100 rad/s, bajo los 40 dB por los polos.
