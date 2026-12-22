*Planteo.*
Por un inductor de 40 mH no circula corriente para $t < 0$, y para $t > 0$ circula $i = te^{-2t}\,\text{A}$; se pide la tensión $v(t)$, con la convención pasiva.

*Ecuaciones.*
Se aplica $v = L\,di/dt$ en cada tramo.

*Solución.*
Para $t < 0$ la corriente es constante (nula) y $v = 0$.
Para $t > 0$, $di/dt = (1 - 2t)e^{-2t}\,\text{A/s}$ y

$$
v(t) = 0.04\,(1 - 2t)e^{-2t}\,\text{V} = 40\,(1 - 2t)e^{-2t}\,\text{mV}
$$

La corriente es continua en $t = 0$, pero su derivada salta de 0 a 1 A/s, así que la tensión salta de 0 a 40 mV.

*Verificación.*
Integrando la tensión se recupera la corriente: $\frac{1}{0.04}\int_0^t 0.04\,(1 - 2\tau)e^{-2\tau}\,d\tau = \left[\tau e^{-2\tau}\right]_0^t = te^{-2t}\,\text{A}$.
La tensión se anula en $t = 0.5\,\text{s}$, donde la corriente pasa por su máximo, $0.5\,e^{-1} = 0.18394\,\text{A}$.
