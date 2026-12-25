*Planteo.*
Un circuito tiene $R_1 = 3\,\Omega$, $R_2 = 10\,\Omega$, $L = 2\,\text{H}$ y $C = 0.1\,\text{F}$; se escala en magnitud por $K_m = 100$ y en frecuencia por $K_f = 10^6$.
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
R_1' = 100 \cdot 3 = 300\,\Omega,
\qquad
R_2' = 100 \cdot 10 = 1\,\text{k}\Omega
$$

$$
L' = \frac{100}{10^6} \cdot 2 = 0.2\,\text{mH},
\qquad
C' = \frac{0.1}{100 \cdot 10^6} = 1\,\text{nF}
$$

*Verificación.*
Las frecuencias del circuito se multiplican por $K_f$: $1/\sqrt{LC} = 1/\sqrt{0.2} = 2.23607\,\text{rad/s}$ pasa a $1/\sqrt{2 \times 10^{-4} \cdot 10^{-9}} = 2.23607 \times 10^6\,\text{rad/s}$.
Las impedancias se multiplican por $K_m$: $\sqrt{L/C} = \sqrt{20} = 4.47214\,\Omega$ pasa a $\sqrt{2 \times 10^{-4}/10^{-9}} = 447.214\,\Omega$, como las resistencias.
