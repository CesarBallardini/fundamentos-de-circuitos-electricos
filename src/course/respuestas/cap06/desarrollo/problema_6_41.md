*Planteo.*
La tensión de un inductor de 2 H es $v = 20\,(1 - e^{-2t})\,\text{V}$, y su corriente inicial es 0.3 A; se piden la corriente y la energía almacenada en $t = 1\,\text{s}$, con la convención pasiva.

*Ecuaciones.*

$$
i(t) = i(0) + \frac{1}{L}\int_0^t v(\tau)\,d\tau, \qquad w = \frac{1}{2}Li^2
$$

*Solución.*

$$
\int_0^t 20\left(1 - e^{-2\tau}\right)d\tau = 20t - 10\left(1 - e^{-2t}\right)\,\text{V}\cdot\text{s}
$$

$$
i(t) = 0.3 + \frac{20t - 10 + 10e^{-2t}}{2} = 10t - 4.7 + 5e^{-2t}\,\text{A}
$$

Con $e^{-2} = 0.135335$:

$$
i(1) = 10 - 4.7 + 0.676676 = 5.97668\,\text{A},
\qquad
w(1) = \tfrac{1}{2} \cdot 2 \cdot 5.97668^2 = 35.721\,\text{J}
$$

*Verificación.*
En $t = 0$, $i = -4.7 + 5 = 0.3\,\text{A}$, y $L\,di/dt = 2\,(10 - 10e^{-2t}) = 20\,(1 - e^{-2t})\,\text{V}$, la tensión dada.
La netlist de la caja da la misma corriente y la misma energía.
