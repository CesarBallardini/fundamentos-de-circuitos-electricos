*Planteo.*
Un circuito RLC en paralelo (esquema propio) tiene $R = 60\,\Omega$, $L = 1\,\text{mH}$ y $C = 50\,\mu\text{F}$.
Se piden su factor de calidad, su frecuencia de resonancia y su ancho de banda.

*Ecuaciones.*
Para el RLC en paralelo,

$$
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
Q = \omega_0 RC,
\qquad
B = \frac{1}{RC}
$$

*Solución.*

$$
\omega_0 = \frac{1}{\sqrt{10^{-3} \cdot 50 \times 10^{-6}}} = 4472.14\,\text{rad/s},
\qquad
Q = 4472.14 \cdot 60 \cdot 50 \times 10^{-6} = 13.4164,
\qquad
B = \frac{1}{60 \cdot 50 \times 10^{-6}} = 333.333\,\text{rad/s}
$$

*Verificación.*
Por otra fórmula, $Q = R/(\omega_0 L) = 60/4.47214 = 13.4164$, y $\omega_0/Q = 4472.14/13.4164 = 333.333\,\text{rad/s}$, el mismo $B$.
La netlist de la caja alimenta el circuito con una fuente de corriente de 1 A, barre la frecuencia y da los mismos $\omega_0$, $Q$ y $B$: la resonancia donde la tensión queda en fase con la corriente, y las frecuencias de media potencia donde cae a $R/\sqrt{2}$.
