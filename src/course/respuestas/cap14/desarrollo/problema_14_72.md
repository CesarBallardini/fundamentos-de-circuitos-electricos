*Planteo.*
Se piden los factores de escala $K_m$ y $K_f$ que llevan una bobina de 4 mH a 1 H y un capacitor de 20 µF a 2 F.

*Ecuaciones.*
Con $L' = (K_m/K_f)L$ y $C' = C/(K_mK_f)$:

$$
\frac{K_m}{K_f} = \frac{1}{4 \times 10^{-3}} = 250,
\qquad
K_mK_f = \frac{20 \times 10^{-6}}{2} = 10^{-5}
$$

*Solución.*
El producto de las dos ecuaciones da $K_m^2 = 250 \cdot 10^{-5} = 2.5 \times 10^{-3}$, y su cociente, $K_f^2 = 10^{-5}/250 = 4 \times 10^{-8}$:

$$
K_m = 0.05,
\qquad
K_f = 2 \times 10^{-4}
$$

*Verificación.*
Con los factores hallados, $L' = (0.05/0.0002) \cdot 0.004 = 250 \cdot 0.004 = 1\,\text{H}$ y $C' = 20 \times 10^{-6}/(0.05 \cdot 0.0002) = 20 \times 10^{-6}/10^{-5} = 2\,\text{F}$.
Los dos factores son menores que 1: se reduce la impedancia y se baja la frecuencia, que es lo que agranda a la vez la bobina y el capacitor.
