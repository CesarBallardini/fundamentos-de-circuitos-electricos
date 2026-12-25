*Planteo.*
Se pide diseñar un circuito RLC en serie (esquema propio) con $B = 20\,\text{rad/s}$ y $\omega_0 = 1000\,\text{rad/s}$, con $R = 10\,\Omega$, y hallar su factor de calidad $Q$.

*Ecuaciones.*
Para el RLC en serie,

$$
B = \frac{R}{L},
\qquad
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
Q = \frac{\omega_0}{B}
$$

*Solución.*

$$
L = \frac{R}{B} = \frac{10}{20} = 0.5\,\text{H},
\qquad
C = \frac{1}{\omega_0^2 L} = \frac{1}{10^6 \cdot 0.5} = 2\,\mu\text{F},
\qquad
Q = \frac{1000}{20} = 50
$$

*Verificación.*
Con los valores hallados, $1/\sqrt{0.5 \cdot 2 \times 10^{-6}} = 1000\,\text{rad/s}$, y por otra fórmula $Q = \omega_0 L/R = 1000 \cdot 0.5/10 = 50$; también $Q = 1/(\omega_0 C R) = 1/(1000 \cdot 2 \times 10^{-6} \cdot 10) = 50$.
La netlist de la caja simula el diseño, mide las frecuencias de media potencia y da el mismo $Q$.
