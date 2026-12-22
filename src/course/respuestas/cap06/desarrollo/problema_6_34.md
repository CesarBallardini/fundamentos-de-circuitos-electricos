*Planteo.*
Por un inductor de 10 mH circula $i = 6e^{-t/2}\,\text{A}$; se piden la tensión y la potencia en $t = 3\,\text{s}$, con la convención pasiva.

*Ecuaciones.*

$$
v = L\,\frac{di}{dt}, \qquad p = v\,i
$$

*Solución.*

$$
v(t) = 0.01 \cdot \left(-\tfrac{1}{2}\right) \cdot 6e^{-t/2} = -30e^{-t/2}\,\text{mV}
$$

Con $e^{-1.5} = 0.223130$: $i(3) = 1.338781\,\text{A}$ y

$$
v(3) = -30 \cdot 0.223130 = -6.6939\,\text{mV},
\qquad
p(3) = -6.6939\,\text{mV} \cdot 1.338781\,\text{A} = -8.9617\,\text{mW}
$$

La potencia es negativa: la corriente decrece y el inductor devuelve energía.

*Verificación.*
La energía es $w = Li^2/2 = 0.18e^{-t}\,\text{J}$ y su derivada en $t = 3\,\text{s}$, $-0.18e^{-3} = -8.9617\,\text{mW}$, es la misma potencia; la netlist de la caja da los mismos valores.
