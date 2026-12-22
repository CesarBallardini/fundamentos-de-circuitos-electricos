*Planteo.*
En la figura 7.130 *b*), la fuente $v_s$ ($+$ arriba) alimenta por el resistor de 5 Ω el nodo superior $a$, del que bajan el resistor de 20 Ω y el inductor de 2 H, con $i$ hacia abajo.
Según la figura 7.130 *a*), $v_s$ es un pulso de 10 V entre $t = 0$ y $t = 1\,\text{s}$: $v_s = 10u(t) - 10u(t-1)\,\text{V}$.
Se pide $i(t)$; el inductor parte sin corriente.

*Ecuaciones.*
Visto desde el inductor, la fuente con los resistores equivale al Thevenin

$$
V_{Th} = v_s \cdot \frac{20}{5 + 20} = 0.8v_s,
\qquad
R_{Th} = 5 \parallel 20 = 4\,\Omega,
\qquad
\tau = \frac{2}{4} = 0.5\,\text{s}
$$

Durante el pulso, $i$ tiende a $8/4 = 2\,\text{A}$; después, a 0.

*Solución.*
Subida desde $i(0) = 0$:

$$
i(t) = 2 - 2e^{-2t}\,\text{A}, \quad 0 < t < 1
$$

En $t = 1\,\text{s}$, $i(1) = 2(1 - e^{-2}) = 1.729329\,\text{A}$, y desde ahí la descarga:

$$
i(t) = 1.729e^{-2(t-1)}\,\text{A}, \quad t > 1
$$

*Verificación.*
Por superposición de los dos escalones, $i = 2(1 - e^{-2t})u(t) - 2(1 - e^{-2(t-1)})u(t-1)$; para $t > 1$ queda $2(1 - e^{-2})e^{-2(t-1)}$, la misma expresión.
En $t = 2\,\text{s}$ las dos formas dan $1.729329e^{-2} = 0.234039\,\text{A}$.
