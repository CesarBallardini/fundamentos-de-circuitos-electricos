*Planteo.*
Se pide diseñar un circuito resonante RLC en paralelo (esquema propio) con $\omega_0 = 10\,\text{rad/s}$ y $Q = 20$, con $R = 10\,\Omega$, y calcular su ancho de banda.

*Ecuaciones.*
Para el RLC en paralelo,

$$
Q = \omega_0 RC,
\qquad
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
B = \frac{\omega_0}{Q}
$$

*Solución.*

$$
C = \frac{Q}{\omega_0 R} = \frac{20}{10 \cdot 10} = 0.2\,\text{F},
\qquad
L = \frac{1}{\omega_0^2 C} = \frac{1}{100 \cdot 0.2} = 0.05\,\text{H},
\qquad
B = \frac{10}{20} = 0.5\,\text{rad/s}
$$

*Verificación.*
Por otras fórmulas del RLC en paralelo: $B = 1/(RC) = 1/(10 \cdot 0.2) = 0.5\,\text{rad/s}$ y $Q = R/(\omega_0 L) = 10/(10 \cdot 0.05) = 20$.
Las frecuencias de media potencia, $\mp 0.25 + \sqrt{10^2 + 0.25^2}$, son 9.75312 y 10.2531 rad/s, separadas por $B$.
El apéndice G imprime $8.796 \times 10^6\,\text{rad/s}$, que no se deduce del enunciado: el ancho de banda es $\omega_0/Q = 0.5\,\text{rad/s}$ cualquiera sea el diseño.
La netlist de la caja simula el diseño y da el mismo $B$.
