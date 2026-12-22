*Planteo.*
Por un capacitor de 2 F circula $i = 6\sin 4t\,\text{A}$, y su tensión inicial es $v(0) = 1\,\text{V}$; se pide $v(t)$.
Con la convención pasiva, la tensión es la inicial más la integral de la corriente dividida por $C$.

*Ecuaciones.*

$$
v(t) = v(0) + \frac{1}{C}\int_0^t i(\tau)\,d\tau
$$

*Solución.*

$$
\int_0^t 6\sin 4\tau\,d\tau = \frac{6}{4}\left(1 - \cos 4t\right) = 1.5\left(1 - \cos 4t\right)\,\text{C}
$$

$$
v(t) = 1 + \frac{1.5}{2}\left(1 - \cos 4t\right) = 1.75 - 0.75\cos 4t\,\text{V}
$$

*Verificación.*
En $t = 0$, $v = 1.75 - 0.75 = 1\,\text{V}$, la condición inicial.
Derivando, $C\,dv/dt = 2 \cdot 0.75 \cdot 4\sin 4t = 6\sin 4t\,\text{A}$, la corriente dada.
