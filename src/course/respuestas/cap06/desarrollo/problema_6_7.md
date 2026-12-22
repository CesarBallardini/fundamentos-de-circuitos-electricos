*Planteo.*
Un capacitor de 50 mF tiene 10 V en $t = 0$, y a partir de ese instante lo recorre la corriente $i = 4t\,\text{mA}$; se pide $v(t)$ para $t > 0$.
Con la convención pasiva, la corriente que entra por el terminal positivo aumenta la tensión.

*Ecuaciones.*

$$
v(t) = v(0) + \frac{1}{C}\int_0^t i(\tau)\,d\tau
$$

*Solución.*

$$
\int_0^t 4 \times 10^{-3}\,\tau\,d\tau = 2 \times 10^{-3}\,t^2\,\text{C}
$$

$$
v(t) = 10 + \frac{2 \times 10^{-3}\,t^2}{0.05} = 10 + 0.04t^2\,\text{V}
$$

*Verificación.*
En $t = 0$ da 10 V, y $C\,dv/dt = 0.05 \cdot 0.08t = 4 \times 10^{-3}\,t\,\text{A} = 4t\,\text{mA}$, la corriente dada.
