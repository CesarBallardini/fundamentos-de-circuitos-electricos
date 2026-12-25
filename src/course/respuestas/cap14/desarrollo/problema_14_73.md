*Planteo.*
Se piden los valores de $R$, $L$ y $C$ que, escalados en magnitud por $K_m = 800$ y en frecuencia por $K_f = 1000$, dan $R' = 12\,\text{k}\Omega$, $L' = 40\,\mu\text{H}$ y $C' = 300\,\text{nF}$.
Es el escalamiento al revés: se despejan los valores originales.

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
R = \frac{R'}{K_m} = \frac{12000}{800} = 15\,\Omega,
\qquad
L = \frac{K_f}{K_m}L' = \frac{1000}{800} \cdot 40\,\mu\text{H} = 50\,\mu\text{H},
\qquad
C = K_mK_fC' = 8 \times 10^5 \cdot 300 \times 10^{-9} = 0.24\,\text{F}
$$

*Verificación.*
Al escalar los valores hallados en el sentido directo: $800 \cdot 15 = 12\,\text{k}\Omega$, $(800/1000) \cdot 50\,\mu\text{H} = 40\,\mu\text{H}$ y $0.24/(800 \cdot 1000) = 300\,\text{nF}$, los valores dados.
El apéndice G imprime 9.6 MΩ, 32 µH y 0.375 pF: se piden los valores que, escalados, dan 12 kΩ, 40 µH y 300 nF; lo impreso escala en sentido contrario.
