*Planteo.*
Por un inductor de 12 mH circula $i(t) = 30te^{-2t}\,\text{A}$ para $t \ge 0$.
Se piden a) la tensión, b) la potencia suministrada en $t = 1\,\text{s}$ y c) la energía almacenada en $t = 1\,\text{s}$, con la convención pasiva.

*Ecuaciones.*

$$
v = L\,\frac{di}{dt}, \qquad p = v\,i, \qquad w = \frac{1}{2}Li^2
$$

*Solución.*
a) Por la regla del producto, $di/dt = 30(1 - 2t)e^{-2t}\,\text{A/s}$, y

$$
v(t) = 0.012 \cdot 30\,(1 - 2t)e^{-2t} = 0.36\,(1 - 2t)e^{-2t}\,\text{V}
$$

b) Con $e^{-2} = 0.135335$: $i(1) = 30 \cdot 0.135335 = 4.06006\,\text{A}$ y $v(1) = -0.36 \cdot 0.135335 = -0.0487207\,\text{V}$:

$$
p(1) = -0.0487207 \cdot 4.06006 = -0.19781\,\text{W}
$$

c)

$$
w(1) = \tfrac{1}{2} \cdot 0.012 \cdot 4.06006^2 = 0.098904\,\text{J}
$$

*Verificación.*
La energía como función del tiempo es $w = 0.006 \cdot 900\,t^2e^{-4t} = 5.4\,t^2e^{-4t}\,\text{J}$; su derivada, $5.4\,(2t - 4t^2)e^{-4t}$, vale en $t = 1$ $-10.8\,e^{-4} = -0.19781\,\text{W}$, la potencia de b).
La netlist de la caja da la misma potencia y la misma energía.
