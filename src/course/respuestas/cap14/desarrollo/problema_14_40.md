*Planteo.*
Un circuito resonante en paralelo (esquema propio) tiene $R = 2\,\text{k}\Omega$ y frecuencias de media potencia de 86 y 90 kHz.
Se piden a) la capacitancia, b) la inductancia, c) la frecuencia de resonancia, d) el ancho de banda y e) el factor de calidad.

*Ecuaciones.*
Para el RLC en paralelo,

$$
B = \omega_2 - \omega_1 = \frac{1}{RC},
\qquad
\omega_0 = \sqrt{\omega_1\omega_2} = \frac{1}{\sqrt{LC}},
\qquad
Q = \frac{\omega_0}{B}
$$

*Solución.*
d) $B = 2\pi(90 - 86) \times 10^3 = 25132.7\,\text{rad/s}$.

a)

$$
C = \frac{1}{RB} = \frac{1}{2000 \cdot 25132.7} = 19.8944\,\text{nF}
$$

c) $f_0 = \sqrt{86 \cdot 90}\,\text{kHz} = 87.9773\,\text{kHz}$, es decir $\omega_0 = 552777\,\text{rad/s}$.

b)

$$
L = \frac{1}{\omega_0^2 C} = \frac{1}{552777^2 \cdot 19.8944 \times 10^{-9}} = 164.501\,\mu\text{H}
$$

e) $Q = \omega_0/B = 87977.3/4000 = 21.9943$.

*Verificación.*
Con los valores hallados, $\omega_{1,2} = \mp B/2 + \sqrt{\omega_0^2 + (B/2)^2}$ devuelve $2\pi \cdot 86$ y $2\pi \cdot 90\,\text{krad/s}$, porque esa fórmula y $\omega_0^2 = \omega_1\omega_2$, $B = \omega_2 - \omega_1$ son la misma relación.
Con $Q \approx 22$ las frecuencias de media potencia son casi simétricas: la media aritmética, 88 kHz, difiere de $f_0$ en 0.03 %.
La netlist de la caja simula el diseño y da los mismos $f_0$, $B$ y $Q$.
