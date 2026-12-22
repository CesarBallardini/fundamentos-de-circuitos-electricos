*Planteo.*
Por un capacitor de 0.5 F, descargado en $t = 0$, circula $i = 6(1 - e^{-t})\,\text{A}$; se piden la tensión y la potencia en $t = 2\,\text{s}$.
Se usa la convención pasiva.

*Ecuaciones.*

$$
v(t) = v(0) + \frac{1}{C}\int_0^t i(\tau)\,d\tau, \qquad p = v\,i
$$

*Solución.*

$$
v(t) = \frac{1}{0.5}\int_0^t 6\left(1 - e^{-\tau}\right)d\tau = 12\left(t - 1 + e^{-t}\right)\,\text{V}
$$

Con $e^{-2} = 0.135335$:

$$
v(2) = 12\,(1 + 0.135335) = 13.6240\,\text{V}, \qquad i(2) = 6\,(1 - 0.135335) = 5.18799\,\text{A}
$$

$$
p(2) = 13.6240 \cdot 5.18799 = 70.681\,\text{W}
$$

*Verificación.*
La integral numérica de la corriente entre 0 y 2 s, dividida por 0.5 F, da 13.6240 V.
La energía almacenada en $t = 2\,\text{s}$, $0.5 \cdot 0.5 \cdot 13.6240^2 = 46.4035\,\text{J}$, coincide con la integral numérica de $p(t)$ entre 0 y 2 s; la netlist de la caja también da 13.6240 V y 70.681 W.
