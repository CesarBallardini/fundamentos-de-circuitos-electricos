*Planteo.*
En la figura 8.76, el resistor de 10 Ω, el inductor de 0.5 H, el capacitor $C$ y el capacitor de 10 mF están en paralelo.
Se pide $C$ para que la respuesta sea subamortiguada con $\alpha = 1\,\text{Np/s}$.

*Ecuaciones.*
Los dos capacitores en paralelo equivalen a uno de $C_t = C + 10\,\text{mF}$, y la red es un *RLC* en paralelo:

$$
\alpha = \frac{1}{2RC_t},
\qquad
\omega_0 = \frac{1}{\sqrt{LC_t}}
$$

*Solución.*

$$
C_t = \frac{1}{2 \cdot 10 \cdot 1} = 0.05\,\text{F} = 50\,\text{mF},
\qquad
C = 50 - 10 = 40\,\text{mF}
$$

Con ese valor, $\omega_0 = 1/\sqrt{0.5 \cdot 0.05} = 6.324555\,\text{rad/s}$.

*Verificación.*
$\omega_0 = 6.324555\,\text{rad/s} > \alpha = 1\,\text{Np/s}$: la respuesta es subamortiguada, con $\omega_d = \sqrt{40 - 1} = 6.244998\,\text{rad/s}$.
Sustitución: $1/(2 \cdot 10 \cdot (0.04 + 0.01)) = 1\,\text{Np/s}$.
