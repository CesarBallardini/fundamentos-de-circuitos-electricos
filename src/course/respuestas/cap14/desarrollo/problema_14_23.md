*Planteo.*
La figura 14.75 es un diagrama de magnitud de Bode por asíntotas: una recta de $+20$ dB/década que llega a 0 dB en 1 rad/s, un tramo plano en 0 dB hasta 10 rad/s y, desde allí, una bajada de $-40$ dB/década.
Se pide $\mathbf{H}(\omega)$.

*Ecuaciones.*
Una pendiente de $+20$ dB/década desde las frecuencias más bajas es un cero en el origen, $j\omega$; la recta $20\log_{10}(K\omega)$ pasa por 0 dB en $\omega = 1$, así que $K = 1$.
Cada cambio de pendiente es una esquina: $-20$ dB/década en 1 rad/s, un polo simple; $-40$ dB/década en 10 rad/s, un polo doble.

*Solución.*

$$
\mathbf{H}(\omega) = \frac{j\omega}{(1 + j\omega)(1 + j\omega/10)^2} = \frac{100\,j\omega}{(j\omega + 1)(j\omega + 10)^2}
$$

La asíntota no distingue un polo doble real de un par de polos complejos con $\omega_n = 10\,\text{rad/s}$; se toma el polo doble, la lectura más simple.

*Verificación.*
Asíntotas de la función hallada: con $\omega \to 0$, $\mathbf{H} \to j\omega$, que vale 0 dB en $\omega = 1$; entre 1 y 10 rad/s, $j\omega/(j\omega) = 1$, 0 dB; a frecuencia muy alta, $\mathbf{H} \to 100/(j\omega)^2$, que en 100 rad/s da $-40\,\text{dB}$, una década después de la esquina de 10 rad/s.
La curva exacta vale $-3.09673\,\text{dB}$ en 1 rad/s y $-6.06381\,\text{dB}$ en 10 rad/s, los 3 y 6 dB de un polo simple y uno doble en sus esquinas.
