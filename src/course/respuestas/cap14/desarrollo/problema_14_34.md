*Planteo.*
Un circuito RLC en paralelo (esquema propio) resuena en 5.6 MHz con $Q = 80$, y su rama resistiva es de 40 kΩ.
Se piden la $L$ y la $C$ de las otras dos ramas.

*Ecuaciones.*
Para el RLC en paralelo, el factor de calidad se escribe de dos maneras:

$$
Q = \frac{R}{\omega_0 L} = \omega_0 RC,
\qquad
\omega_0 = 2\pi \cdot 5.6 \times 10^6 = 3.51858 \times 10^7\,\text{rad/s}
$$

*Solución.*

$$
L = \frac{R}{\omega_0 Q} = \frac{40000}{3.51858 \times 10^7 \cdot 80} = 14.2103\,\mu\text{H},
\qquad
C = \frac{Q}{\omega_0 R} = \frac{80}{3.51858 \times 10^7 \cdot 40000} = 56.8411\,\text{pF}
$$

*Verificación.*
Con los valores hallados, $1/\sqrt{LC} = 3.51858 \times 10^7\,\text{rad/s}$, la resonancia pedida: las reactancias $\omega_0 L$ y $1/(\omega_0 C)$ valen las dos $500\,\Omega$, y $R$ es 80 veces ese valor.
El ancho de banda que resulta es $1/(RC) = \omega_0/Q = 439823\,\text{rad/s}$ (70 kHz).
