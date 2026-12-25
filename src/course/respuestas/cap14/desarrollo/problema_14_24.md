*Planteo.*
La figura 14.76 es el diagrama de magnitud por asíntotas de un preamplificador: 40 dB hasta 50 rad/s, una bajada hasta 0 dB en 500 rad/s, un tramo plano hasta 2122 rad/s (impreso «2,122», con la coma de los miles) y otra bajada; las dos bajadas llevan el rótulo «20 dB/década».
Se pide $H(s)$.
Errata del enunciado: rotula 20 dB/década un tramo que baja 40 dB en una década; se toman los rótulos, y la nota da la función que respeta los niveles.

*Ecuaciones.*
El nivel de baja frecuencia da $K$: $20\log_{10} K = 40\,\text{dB}$, $K = 100$.
Con las pendientes rotuladas, la bajada de $-20$ dB/década en 50 rad/s es un polo simple, el tramo plano desde 500 rad/s pide un cero simple que la compense, y la segunda bajada es un polo simple en 2122 rad/s.

*Solución.*

$$
H(s) = \frac{100\,(1 + s/500)}{(1 + s/50)(1 + s/2122)}
$$

Con esta función el tramo medio baja sólo hasta 20 dB en 500 rad/s, no hasta los 0 dB dibujados.
Si en cambio se respetan los niveles, la bajada entre 50 y 500 rad/s es de $-40$ dB/década, un polo doble en 50 y un cero doble en 500:

$$
H(s) = \frac{100\,(1 + s/500)^2}{(1 + s/50)^2(1 + s/2122)}
$$

*Verificación.*
Pendiente del tramo dibujado: de 40 a 0 dB entre 50 y 500 rad/s, una década, son $-40$ dB/década, el doble del rótulo; de ahí las dos lecturas.
Asíntotas de la primera función: 40 dB en cd; en el tramo medio, $100 \cdot 50/500 = 10$, 20 dB; a frecuencia muy alta, $H \to 100 \cdot 50 \cdot 2122/(500\,s) = 21220/s$, que llega a 0 dB en 21220 rad/s, una década después de la esquina de 2122 rad/s.
Asíntotas de la segunda: en el tramo medio, $100 \cdot (50/500)^2 = 1$, 0 dB, el nivel dibujado.
La curva exacta de la primera vale $37.0305\,\text{dB}$ en 50 rad/s, $22.7324\,\text{dB}$ en 500 rad/s y $17.2220\,\text{dB}$ en 2122 rad/s.
