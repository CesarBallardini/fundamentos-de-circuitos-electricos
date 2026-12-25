*Planteo.*
Un circuito resonante en paralelo tiene un factor de calidad de 120 y resuena en $6 \times 10^6\,\text{rad/s}$.
Se piden el ancho de banda y las frecuencias de media potencia.

*Ecuaciones.*
El ancho de banda es la resonancia dividida por el factor de calidad, y las frecuencias de media potencia, exactas, son

$$
B = \frac{\omega_0}{Q},
\qquad
\omega_{1,2} = \mp\frac{B}{2} + \sqrt{\omega_0^2 + \left(\frac{B}{2}\right)^2}
$$

*Solución.*

$$
B = \frac{6 \times 10^6}{120} = 50\,\text{krad/s}
$$

Con $\sqrt{(6 \times 10^6)^2 + 25000^2} = 6000052.08\,\text{rad/s}$:

$$
\omega_1 = 5975052.08\,\text{rad/s},
\qquad
\omega_2 = 6025052.08\,\text{rad/s}
$$

*Verificación.*
$\omega_2 - \omega_1 = 50000\,\text{rad/s} = B$, y $\omega_1\omega_2 = 6000052.08^2 - 25000^2 = 36 \times 10^{12}$, es decir $\sqrt{\omega_1\omega_2} = \omega_0$, como debe ser.
Con $Q = 120$, la aproximación de alto $Q$, $\omega_0 \mp B/2$, da $5.975 \times 10^6$ y $6.025 \times 10^6\,\text{rad/s}$, a 52 rad/s de las exactas.
El apéndice G imprime 14.21 µH y 56.84 pF: es la respuesta del problema 14.34, correcta para ese problema.
