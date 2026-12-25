*Planteo.*
Un circuito RLC en serie (esquema propio) tiene $R = 10\,\Omega$, $\omega_0 = 40\,\text{rad/s}$ y $B = 5\,\text{rad/s}$.
Se piden $L$ y $C$ después de escalarlo a) en magnitud por 600, b) en frecuencia por 1000 y c) en magnitud por 40 y en frecuencia por $10^5$.

*Ecuaciones.*
Para el RLC en serie, $B = R/L$ y $\omega_0 = 1/\sqrt{LC}$; el escalamiento da

$$
L' = \frac{K_m}{K_f}L,
\qquad
C' = \frac{C}{K_mK_f}
$$

*Solución.*
Antes de escalar,

$$
L = \frac{R}{B} = \frac{10}{5} = 2\,\text{H},
\qquad
C = \frac{1}{\omega_0^2L} = \frac{1}{1600 \cdot 2} = 0.3125\,\text{mF}
$$

a) $K_m = 600$, $K_f = 1$: $L' = 600 \cdot 2 = 1200\,\text{H}$ y $C' = 0.3125 \times 10^{-3}/600 = 0.520833\,\mu\text{F}$.

b) $K_m = 1$, $K_f = 1000$: $L' = 2/1000 = 2\,\text{mH}$ y $C' = 0.3125 \times 10^{-3}/1000 = 0.3125\,\mu\text{F}$.

c) $K_m = 40$, $K_f = 10^5$: $L' = (40/10^5) \cdot 2 = 0.8\,\text{mH}$ y $C' = 0.3125 \times 10^{-3}/(4 \times 10^6) = 78.125\,\text{pF}$.

*Verificación.*
Con los valores escalados, $\omega_0' = 1/\sqrt{L'C'}$ y $B' = R'/L'$ son 40 y 5 rad/s en a) (sólo cambia la magnitud), 40000 y 5000 rad/s en b) y $4 \times 10^6$ y $5 \times 10^5\,\text{rad/s}$ en c), es decir $K_f$ veces los originales, con $R' = K_m \cdot 10\,\Omega$.
El apéndice G imprime en c) 8 mH y 7.81 pF: los valores son 0.8 mH y 78.1 pF, con $K_m = 40$ y $K_f = 10^5$; cada valor impreso está desplazado en un factor 10.
