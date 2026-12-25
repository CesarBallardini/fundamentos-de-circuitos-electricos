*Planteo.*
Se pide demostrar que a) un filtro pasabanda tiene $\mathbf{H}(s) = sB/(s^2 + sB + \omega_0^2)$ y b) uno rechazabanda, $\mathbf{H}(s) = (s^2 + \omega_0^2)/(s^2 + sB + \omega_0^2)$, con $B$ el ancho de banda y $\omega_0$ la frecuencia central.
Se toma como realización el RLC en serie alimentado por $\mathbf{V}_i$: la salida en $R$ da el pasabanda, y la salida en la rama de $L$ y $C$ en serie, el rechazabanda.

*Ecuaciones.*
Divisor de tensión, multiplicando numerador y denominador por $s/L$:

$$
\mathbf{H}_a(s) = \frac{R}{R + sL + 1/(sC)} = \frac{s\,R/L}{s^2 + s\,R/L + 1/(LC)},
\qquad
\mathbf{H}_b(s) = \frac{sL + 1/(sC)}{R + sL + 1/(sC)} = \frac{s^2 + 1/(LC)}{s^2 + s\,R/L + 1/(LC)}
$$

*Solución.*
Con $B = R/L$ y $\omega_0^2 = 1/(LC)$, las dos funciones toman la forma pedida:

$$
\mathbf{H}_a(s) = \frac{sB}{s^2 + sB + \omega_0^2},
\qquad
\mathbf{H}_b(s) = \frac{s^2 + \omega_0^2}{s^2 + sB + \omega_0^2}
$$

Falta ver que $B$ y $\omega_0$ son el ancho de banda y la frecuencia central.
En $s = j\omega$, $\mathbf{H}_a = j\omega B/(\omega_0^2 - \omega^2 + j\omega B)$ vale 1 en $\omega_0$, su máximo, y

$$
|\mathbf{H}_a|^2 = \frac{\omega^2B^2}{(\omega_0^2 - \omega^2)^2 + \omega^2B^2} = \frac{1}{2}
\iff
\omega^2 \pm B\omega - \omega_0^2 = 0
\iff
\omega_{1,2} = \mp\frac{B}{2} + \sqrt{\omega_0^2 + \left(\frac{B}{2}\right)^2}
$$

de modo que $\omega_2 - \omega_1 = B$ y $\omega_1\omega_2 = \omega_0^2$: $B$ es el ancho de banda y $\omega_0$, la media geométrica de las frecuencias de media potencia.
Para b), $\mathbf{H}_b = 1 - \mathbf{H}_a$ vale 0 en $\omega_0$ y 1 en cd y a frecuencia muy alta, y $|\mathbf{H}_b|^2 = (\omega_0^2 - \omega^2)^2/[(\omega_0^2 - \omega^2)^2 + \omega^2B^2]$ vale 1/2 en las mismas $\omega_1$ y $\omega_2$: la banda rechazada tiene el mismo ancho $B$, centrado en $\omega_0$.

*Verificación.*
Con datos supuestos, $\omega_0 = 10\,\text{rad/s}$ y $B = 2\,\text{rad/s}$: $\omega_{1,2} = \mp 1 + \sqrt{101}$ son 9.04988 y 11.0499 rad/s, de producto 100 y diferencia 2, y en ellas $|\mathbf{H}_a| = |\mathbf{H}_b| = 0.707107$.
En esas mismas condiciones, $\mathbf{H}_a(j5) + \mathbf{H}_b(j5) = 1$, como exige que las dos salidas sumen la tensión de la fuente.
