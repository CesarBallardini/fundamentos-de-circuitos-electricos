*Planteo.*
La tensión de un inductor de 200 mH es $v(t) = 3t^2 + 2t + 4\,\text{V}$ para $t > 0$, y su corriente inicial es $i(0) = 1\,\text{A}$; se pide $i(t)$, con la convención pasiva.

*Ecuaciones.*

$$
i(t) = i(0) + \frac{1}{L}\int_0^t v(\tau)\,d\tau
$$

*Solución.*

$$
\int_0^t \left(3\tau^2 + 2\tau + 4\right)d\tau = t^3 + t^2 + 4t\,\text{V}\cdot\text{s}
$$

$$
i(t) = 1 + \frac{t^3 + t^2 + 4t}{0.2} = 5t^3 + 5t^2 + 20t + 1\,\text{A}
$$

*Verificación.*
En $t = 0$ da 1 A, y $L\,di/dt = 0.2\,(15t^2 + 10t + 20) = 3t^2 + 2t + 4\,\text{V}$, la tensión dada.
