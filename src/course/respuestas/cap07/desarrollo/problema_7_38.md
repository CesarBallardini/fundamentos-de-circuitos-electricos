*Planteo.*
Un circuito de primer orden queda descrito por $di/dt + 3i = 2u(t)$.
Se pide $i(t)$ para $t > 0$ con $i(0) = 0$.

*Ecuaciones.*
Para $t > 0$ el escalón vale 1; dividiendo por 3, la ecuación toma la forma $\tau\,di/dt + i = i(\infty)$:

$$
\frac{1}{3}\,\frac{di}{dt} + i = \frac{2}{3}
$$

y su solución es $i(t) = i(\infty) + [i(0) - i(\infty)]\,e^{-t/\tau}$.

*Solución.*

$$
\tau = \frac{1}{3}\,\text{s},
\qquad
i(\infty) = \frac{2}{3} = 0.6667\,\text{A},
\qquad
i(t) = 0.6667 - 0.6667e^{-3t}\,\text{A}, \quad t > 0
$$

*Verificación.*
$di/dt + 3i = 2e^{-3t} + 2 - 2e^{-3t} = 2$ e $i(0) = 0$.
