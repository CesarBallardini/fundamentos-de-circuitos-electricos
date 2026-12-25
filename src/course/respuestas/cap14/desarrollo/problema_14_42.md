*Planteo.*
En la figura 14.81 a), entre los bornes de la izquierda están en serie el resistor de 2 Ω, la bobina de 1 H, el capacitor de 0.4 F y el resistor de 6 Ω.
En la b), entre los bornes están en paralelo la bobina de 20 mH, el resistor de 2 kΩ y la rama de los capacitores de 3 µF y 6 µF en serie.
Se piden $\omega_0$, $Q$ y $B$ de cada uno.

*Ecuaciones.*
a) Es un RLC en serie con $R = 2 + 6 = 8\,\Omega$:

$$
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
Q = \frac{\omega_0 L}{R},
\qquad
B = \frac{R}{L}
$$

b) Los capacitores en serie dan $C = 3 \cdot 6/(3 + 6) = 2\,\mu\text{F}$, y es un RLC en paralelo:

$$
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
Q = \omega_0 RC,
\qquad
B = \frac{1}{RC}
$$

*Solución.*
a)

$$
\omega_0 = \frac{1}{\sqrt{1 \cdot 0.4}} = 1.58114\,\text{rad/s},
\qquad
Q = \frac{1.58114 \cdot 1}{8} = 0.197642,
\qquad
B = \frac{8}{1} = 8\,\text{rad/s}
$$

b)

$$
\omega_0 = \frac{1}{\sqrt{0.02 \cdot 2 \times 10^{-6}}} = 5000\,\text{rad/s},
\qquad
Q = 5000 \cdot 2000 \cdot 2 \times 10^{-6} = 20,
\qquad
B = \frac{1}{2000 \cdot 2 \times 10^{-6}} = 250\,\text{rad/s}
$$

*Verificación.*
a) $Q = 1/(\omega_0 RC) = 1/(1.58114 \cdot 8 \cdot 0.4) = 0.197642$ y $\omega_0/Q = 8\,\text{rad/s}$; con un $Q$ tan bajo las frecuencias de media potencia son muy asimétricas, $\mp 4 + \sqrt{2.5 + 16}$, es decir 0.301163 y 8.30116 rad/s, cuyo producto es $\omega_0^2 = 2.5$.
b) $Q = R/(\omega_0 L) = 2000/100 = 20$ y $\omega_0/Q = 250\,\text{rad/s}$.
La netlist de la caja simula el circuito b) y da los mismos $\omega_0$, $Q$ y $B$.
