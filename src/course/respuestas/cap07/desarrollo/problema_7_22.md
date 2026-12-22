*Planteo.*
En la figura 7.102, entre la línea superior y la inferior hay tres ramas: el resistor de 5 Ω, el inductor de 2 H en serie con el resistor de 1 Ω, recorridos por $i(t)$ hacia abajo, y el resistor de 20 Ω, con $v(t)$ ($+$ arriba).
Se piden $i(t)$ y $v(t)$ para $t > 0$ con $i(0) = 10\,\text{A}$.

*Ecuaciones.*
Desde los terminales del inductor se ve el resistor de 1 Ω en serie con el paralelo de 5 Ω y 20 Ω:

$$
R_{eq} = 1 + \frac{5 \cdot 20}{5 + 20},
\qquad
\tau = \frac{L}{R_{eq}},
\qquad
i(t) = i(0)\,e^{-t/\tau}
$$

La corriente $i$ sale de la línea superior por la rama central y vuelve a ella por los resistores de 5 Ω y 20 Ω, de abajo hacia arriba; por eso la línea superior queda por debajo de la inferior:

$$
v = -(5 \parallel 20)\,i
$$

*Solución.*

$$
R_{eq} = 1 + 4 = 5\,\Omega,
\qquad
\tau = \frac{2}{5} = 0.4\,\text{s},
\qquad
i(t) = 10e^{-2.5t}\,\text{A}
$$

$$
v(t) = -4 \cdot 10e^{-2.5t} = -40e^{-2.5t}\,\text{V}, \quad t > 0
$$

*Verificación.*
Por la rama central, $v = L\,di/dt + 1 \cdot i = 2 \cdot (-25e^{-2.5t}) + 10e^{-2.5t} = -40e^{-2.5t}\,\text{V}$, el mismo resultado.
