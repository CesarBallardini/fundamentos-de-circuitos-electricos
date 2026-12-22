*Planteo.*
Un reactor de 20 mH tiene, en todo instante, una corriente $i(t)$ de igual módulo que su tensión; $i(0) = 2\,\text{A}$.
Se pide $i(t)$.

*Ecuaciones.*
Con la convención pasiva, $v = L\,di/dt$ y la condición es $v = \pm i$:

$$
L\,\frac{di}{dt} = \pm i
\quad\Rightarrow\quad
i(t) = i(0)\,e^{\pm t/L}
$$

Sin una fuente que lo alimente, el reactor sólo puede entregar la energía que tiene, así que se toma la solución que decae, $v = -i$.

*Solución.*
Con $1/L = 50\,\text{s}^{-1}$:

$$
i(t) = 2e^{-50t}\,\text{A}
$$

La otra elección de signo, $v = i$, daría $i = 2e^{50t}\,\text{A}$, que crece sin límite.

*Verificación.*
$v = 0.02 \cdot (-100)\,e^{-50t} = -2e^{-50t}\,\text{V}$: el mismo módulo que $i$ en todo instante, y $i(0) = 2\,\text{A}$.
La potencia $vi = -4e^{-100t}\,\text{W}$ es negativa (el reactor entrega energía) y su integral, $-0.04\,\text{J}$, es toda la energía inicial, $\tfrac{1}{2} \cdot 0.02 \cdot 2^2 = 0.04\,\text{J}$.
