*Planteo.*
En la figura 7.124, la fuente $v_s$ ($+$ arriba) alimenta por el resistor de 6 Ω el nodo superior $a$; de $a$ bajan el resistor de 3 Ω y la rama del resistor de 4 Ω con el inductor de 1.5 H, cuya tensión es $v_o$ ($+$ arriba).
Se pide la respuesta de escalón $v_o(t)$ a $v_s = 18u(t)\,\text{V}$; el inductor parte sin corriente.

*Ecuaciones.*
Visto desde $a$, la fuente con los resistores de 6 Ω y 3 Ω equivale al Thevenin

$$
V_{Th} = 18 \cdot \frac{3}{6 + 3} = 6\,\text{V},
\qquad
R_{Th} = 6 \parallel 3 = 2\,\Omega
$$

La corriente $i$ del inductor (hacia abajo) va de $i(0) = 0$ a $i(\infty) = 6/(2 + 4)$, con $\tau = 1.5/(2 + 4)$, y $v_o = L\,di/dt$.

*Solución.*

$$
i(\infty) = 1\,\text{A},
\qquad
\tau = 0.25\,\text{s},
\qquad
i(t) = 1 - e^{-4t}\,\text{A}
$$

$$
v_o(t) = 1.5 \cdot 4e^{-4t} = 6e^{-4t}\,\text{V}, \quad t > 0
$$

con $v_o(0^+) = 6\,\text{V}$ y $v_o(\infty) = 0$.

*Verificación.*
LTK en la malla del Thevenin: $v_o = 6 - (2 + 4)i = 6 - 6(1 - e^{-4t}) = 6e^{-4t}\,\text{V}$.
En $t = 0^+$ el inductor, sin corriente, es un circuito abierto y su tensión es la de $a$ en vacío, 6 V.
