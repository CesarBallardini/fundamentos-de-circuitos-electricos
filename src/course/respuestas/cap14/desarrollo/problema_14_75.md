*Planteo.*
Un circuito RLC con $R = 20\,\Omega$, $L = 4\,\text{H}$ y $C = 1\,\text{F}$ se escala en magnitud por $K_m = 10$ y en frecuencia por $K_f = 10^5$.
Se piden los nuevos valores, que no dependen de cómo estén conectados los elementos.

*Ecuaciones.*

$$
R' = K_mR,
\qquad
L' = \frac{K_m}{K_f}L,
\qquad
C' = \frac{C}{K_mK_f}
$$

*Solución.*

$$
R' = 10 \cdot 20 = 200\,\Omega,
\qquad
L' = \frac{10}{10^5} \cdot 4 = 0.4\,\text{mH},
\qquad
C' = \frac{1}{10 \cdot 10^5} = 1\,\mu\text{F}
$$

*Verificación.*
Las frecuencias se multiplican por $K_f$: $1/\sqrt{LC} = 0.5\,\text{rad/s}$ pasa a $1/\sqrt{4 \times 10^{-4} \cdot 10^{-6}} = 5 \times 10^4\,\text{rad/s}$.
Las impedancias se multiplican por $K_m$: $\sqrt{L/C} = 2\,\Omega$ pasa a $\sqrt{4 \times 10^{-4}/10^{-6}} = 20\,\Omega$.
Las constantes de tiempo se dividen por $K_f$: $L/R = 0.2\,\text{s}$ pasa a $4 \times 10^{-4}/200 = 2\,\mu\text{s}$.
