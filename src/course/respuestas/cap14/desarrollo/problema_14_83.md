*Planteo.*
En la figura 14.100, la fuente $v_s$ llega por el resistor de 10 kΩ a un nodo del que salen el capacitor de 1 µF hacia la salida y el resistor de 20 kΩ hacia la entrada no inversora de un seguidor, que tiene el capacitor de 5 µF a tierra.
Se pide escalarlo en magnitud por $K_m = 100$ y en frecuencia por $K_f = 10^5$.

*Ecuaciones.*

$$
R' = K_mR,
\qquad
C' = \frac{C}{K_mK_f}
$$

El amplificador operacional no tiene elementos que escalar: el seguidor sigue siendo un seguidor.

*Solución.*

$$
R_1' = 100 \cdot 10\,\text{k}\Omega = 1\,\text{M}\Omega,
\qquad
R_2' = 100 \cdot 20\,\text{k}\Omega = 2\,\text{M}\Omega
$$

$$
C_1' = \frac{1\,\mu\text{F}}{100 \cdot 10^5} = 0.1\,\text{pF},
\qquad
C_2' = \frac{5\,\mu\text{F}}{100 \cdot 10^5} = 0.5\,\text{pF}
$$

*Verificación.*
Con la función del problema 14.70, $\mathbf{H}(s) = 1/(s^2R_1R_2C_1C_2 + s(R_1 + R_2)C_2 + 1)$, la frecuencia natural $1/\sqrt{R_1R_2C_1C_2}$ es 31.6228 rad/s antes y $1/\sqrt{10^6 \cdot 2 \times 10^6 \cdot 10^{-13} \cdot 5 \times 10^{-13}} = 3.16228 \times 10^6\,\text{rad/s}$ después, $K_f$ veces mayor.
El factor $\sqrt{R_1R_2C_1C_2}/((R_1 + R_2)C_2) = 0.210819$ es el mismo en los dos circuitos: el escalamiento conserva la forma de la respuesta.
