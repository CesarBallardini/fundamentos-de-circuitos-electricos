*Planteo.*
Un circuito RLC en paralelo (esquema propio) tiene $R = 5\,\text{k}\Omega$, $L = 8\,\text{mH}$ y $C = 60\,\mu\text{F}$.
Se piden a) la frecuencia de resonancia, b) el ancho de banda y c) el factor de calidad.

*Ecuaciones.*
Para el RLC en paralelo,

$$
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
B = \frac{1}{RC},
\qquad
Q = \frac{\omega_0}{B}
$$

*Solución.*

$$
\text{a)}\ \omega_0 = \frac{1}{\sqrt{0.008 \cdot 60 \times 10^{-6}}} = 1443.38\,\text{rad/s},
\qquad
\text{b)}\ B = \frac{1}{5000 \cdot 60 \times 10^{-6}} = 3.33333\,\text{rad/s}
$$

$$
\text{c)}\ Q = \frac{1443.38}{3.33333} = 433.013
$$

*Verificación.*
Por otra fórmula, $Q = R/(\omega_0 L) = 5000/11.547 = 433.013$, igual a $\omega_0 RC$.
El apéndice G imprime 40 Ω, 2.5 µH, 10 µF, 2.5 krad/s, 198.75 krad/s y 202.25 krad/s: es la respuesta del problema 14.36, y en ella $\omega_2 = \omega_1 + B = 201.25\,\text{krad/s}$, no 202.25, un dígito cambiado.
La netlist de la caja simula el circuito y da los mismos $\omega_0$, $B$ y $Q$.
