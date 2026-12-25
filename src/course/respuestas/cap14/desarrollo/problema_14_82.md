*Planteo.*
En la figura 14.99, un amplificador inversor lleva el resistor de 1 Ω a la entrada y, en la realimentación, el resistor de 2 Ω en paralelo con el capacitor de 1 F.
Se pide escalarlo para que su frecuencia de quiebre pase de 1 rad/s a 200 rad/s, con un capacitor de 1 µF.
Errata del enunciado: el circuito dibujado tiene su esquina en 0.5 rad/s, no en 1 rad/s; se escala el circuito dibujado, y la nota da el diseño que llega a 200 rad/s.

*Ecuaciones.*
El inversor da $\mathbf{H}(s) = -(R_f/R_i)/(1 + sR_fC_f)$, con quiebre en $1/(R_fC_f)$; el escalamiento:

$$
R' = K_mR,
\qquad
C' = \frac{C}{K_mK_f}
$$

*Solución.*
Como pide el enunciado, $K_f = 200/1 = 200$; el capacitor de 1 µF fija $K_m$:

$$
K_m = \frac{C}{C'K_f} = \frac{1}{10^{-6} \cdot 200} = 5000
$$

$$
R_i' = 5000 \cdot 1 = 5\,\text{k}\Omega,
\qquad
R_f' = 5000 \cdot 2 = 10\,\text{k}\Omega,
\qquad
C_f' = 1\,\mu\text{F}
$$

El quiebre del circuito dibujado, $1/(2 \cdot 1) = 0.5\,\text{rad/s}$, pasa con $K_f = 200$ a 100 rad/s.
Para llegar a 200 rad/s se necesitan $K_f = 400$ y $K_m = 1/(10^{-6} \cdot 400) = 2500$: $R_i' = 2.5\,\text{k}\Omega$ y $R_f' = 5\,\text{k}\Omega$.

*Verificación.*
Con los valores escalados, $1/(R_f'C_f') = 1/(10^4 \cdot 10^{-6}) = 100\,\text{rad/s} = 200 \cdot 0.5$, y en el segundo diseño $1/(5000 \cdot 10^{-6}) = 200\,\text{rad/s}$.
Caso límite: la ganancia de cd, $-R_f'/R_i' = -2$, es la del circuito original en los dos diseños, porque el escalamiento en magnitud multiplica por igual los dos resistores.
