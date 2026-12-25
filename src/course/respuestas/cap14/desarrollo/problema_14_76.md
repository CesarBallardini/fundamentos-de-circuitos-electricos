*Planteo.*
Un circuito RLC en paralelo (esquema propio) tiene $R = 5\,\text{k}\Omega$, $L = 10\,\text{mH}$ y $C = 20\,\mu\text{F}$; se escala en magnitud por $K_m = 500$ y en frecuencia por $K_f = 10^5$.
Se piden los valores resultantes de $R$, $L$ y $C$.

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
R' = 500 \cdot 5000 = 2.5\,\text{M}\Omega,
\qquad
L' = \frac{500}{10^5} \cdot 0.01 = 50\,\mu\text{H},
\qquad
C' = \frac{20 \times 10^{-6}}{500 \cdot 10^5} = 0.4\,\text{pF}
$$

*Verificación.*
La resonancia se multiplica por $K_f$: $1/\sqrt{LC} = 1/\sqrt{0.01 \cdot 2 \times 10^{-5}} = 2236.07\,\text{rad/s}$ pasa a $1/\sqrt{5 \times 10^{-5} \cdot 4 \times 10^{-13}} = 2.23607 \times 10^8\,\text{rad/s}$.
El factor de calidad no cambia: $Q = R\sqrt{C/L}$ vale $5000\sqrt{2 \times 10^{-3}} = 223.607$ antes y $2.5 \times 10^6\sqrt{4 \times 10^{-13}/5 \times 10^{-5}} = 223.607$ después, porque el escalamiento conserva la forma de la respuesta.
