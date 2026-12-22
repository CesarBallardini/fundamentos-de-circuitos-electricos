*Planteo.*
En la figura 7.127, la fuente $u(t-1)\,\text{V}$ ($+$ arriba) alimenta por el resistor de 3 Ω el nodo central $a$, y la fuente $u(t)\,\text{V}$ ($+$ arriba) lo alimenta por el resistor de 6 Ω desde la derecha; de $a$ baja el inductor de 2 H, con $i$ hacia abajo.
Se pide $i(t)$ con $i(0) = 0$.

*Ecuaciones.*
Con las dos fuentes en cortocircuito, el inductor ve los dos resistores en paralelo:

$$
R_{Th} = 3 \parallel 6 = 2\,\Omega,
\qquad
\tau = \frac{2}{2} = 1\,\text{s}
$$

En cd el inductor pone $a$ a 0 V, y cada fuente aporta su tensión dividida por su resistor.
Para $0 < t < 1$ actúa sólo $u(t)$: $i(\infty) = 1/6\,\text{A}$.
Para $t > 1$ actúan las dos: $i(\infty) = 1/6 + 1/3 = 0.5\,\text{A}$.

*Solución.*
Primer tramo, desde $i(0) = 0$:

$$
i(t) = 0.1667 - 0.1667e^{-t}\,\text{A}, \quad 0 < t < 1
$$

En $t = 1\,\text{s}$, $i(1) = \tfrac{1}{6}(1 - e^{-1}) = 0.105353\,\text{A}$, y el segundo tramo es

$$
i(t) = 0.5 + (0.105353 - 0.5)e^{-(t-1)} = 0.5 - 0.3946e^{-(t-1)}\,\text{A}, \quad t > 1
$$

*Verificación.*
Por superposición de las dos respuestas de escalón, $i = \tfrac{1}{6}(1 - e^{-t})u(t) + \tfrac{1}{3}(1 - e^{-(t-1)})u(t-1)$.
Para $t > 1$ queda $0.5 - (\tfrac{1}{6}e^{-1} + \tfrac{1}{3})e^{-(t-1)}$, y $\tfrac{1}{6}e^{-1} + \tfrac{1}{3} = 0.394647$, el mismo coeficiente.
