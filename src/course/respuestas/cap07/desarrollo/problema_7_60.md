*Planteo.*
En la figura 7.125, la fuente $4u(t)\,\text{A}$ (flecha hacia arriba), el resistor de 5 Ω, el inductor de 8 H y el resistor de 20 Ω están en paralelo; la tensión común es $v$ ($+$ arriba).
Se pide $v(t)$ para $t > 0$, con la corriente inicial del inductor igual a cero.

*Ecuaciones.*
Con la fuente de corriente abierta, el inductor ve los dos resistores en paralelo:

$$
R_{Th} = 5 \parallel 20 = 4\,\Omega,
\qquad
\tau = \frac{8}{4}
$$

La corriente del inductor $i_L$ (hacia abajo) va de 0 a 4 A, porque en cd el inductor pone en cortocircuito a los resistores; la tensión es $v = L\,di_L/dt$.

*Solución.*

$$
\tau = 2\,\text{s},
\qquad
i_L(t) = 4 - 4e^{-t/2}\,\text{A}
$$

$$
v(t) = 8 \cdot \frac{4}{2}e^{-t/2} = 16e^{-t/2}\,\text{V}, \quad t > 0
$$

con $v(0^+) = 16\,\text{V}$ y $v(\infty) = 0$.

*Verificación.*
LCK en el nodo superior: $4 = v/5 + v/20 + i_L$, es decir, $v = 4(4 - i_L) = 16e^{-t/2}\,\text{V}$.
En $t = 0^+$ el inductor, sin corriente, es un circuito abierto: los 4 A pasan por $5 \parallel 20 = 4\,\Omega$ y dan 16 V.
