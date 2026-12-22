*Planteo.*
En la figura 7.108, la fuente de 12 V, el resistor de 6 Ω y la llave llegan al nodo superior, del que bajan el resistor de 30 Ω y el capacitor de 1 F, con $v$ ($+$ arriba).
La llave se cierra en $t = 0$ después de estar abierta mucho tiempo; se pide $v(t)$ para $t > 0$.

*Ecuaciones.*
Con la llave abierta, el capacitor se descargó por completo en el de 30 Ω: $v(0) = 0$.
Con la llave cerrada, el capacitor ve el Thevenin de la fuente, el de 6 Ω y el de 30 Ω:

$$
V_{Th} = 12 \cdot \frac{30}{6 + 30},
\qquad
R_{Th} = \frac{6 \cdot 30}{6 + 30},
\qquad
v(t) = V_{Th} + [v(0) - V_{Th}]\,e^{-t/\tau}
$$

*Solución.*

$$
V_{Th} = 10\,\text{V},
\qquad
R_{Th} = 5\,\Omega,
\qquad
\tau = 5 \cdot 1 = 5\,\text{s}
$$

$$
v(t) = 10 - 10e^{-t/5}\,\text{V}, \quad t > 0
$$

*Verificación.*
LCK en el nodo superior para $t > 0$, con $e = e^{-t/5}$: llega $(12 - v)/6 = 0.3333 + 1.6667e$ por el de 6 Ω; bajan $v/30 = 0.3333 - 0.3333e$ por el de 30 Ω y $C\,dv/dt = 2e$ por el capacitor, que suman $0.3333 + 1.6667e$.
