*Planteo.*
En la figura 6.83, la fuente $i_s = 3e^{-t}\,\text{mA}$ (flecha hacia arriba) alimenta el reactor de 20 mH (con $i_1$ hacia abajo y $v_o$, $+$ arriba) en paralelo con la rama de 4 mH y 6 mH en serie (con $i_2$ hacia abajo).
Se piden a) $L_{eq}$, $i_1(t)$ e $i_2(t)$, b) $v_o(t)$ y c) la energía del reactor de 20 mH en $t = 1\,\text{s}$.
Las corrientes iniciales se toman repartidas en la misma proporción que $i_s(0) = 3\,\text{mA}$: $i_1(0) = 1\,\text{mA}$ e $i_2(0) = 2\,\text{mA}$, como supone la nota.

*Ecuaciones.*
La rama derecha vale $4 + 6 = 10\,\text{mH}$, en paralelo con 20 mH.
Divisor inductivo de corriente (problema 6.59) y tensión común:

$$
i_1 = \frac{10}{20 + 10}\,i_s,
\qquad
i_2 = \frac{20}{20 + 10}\,i_s,
\qquad
v_o = L_{eq}\,\frac{di_s}{dt},
\qquad
w = \tfrac{1}{2}L i_1^2
$$

*Solución.*
a)

$$
L_{eq} = \frac{20 \cdot 10}{20 + 10} = 6.6667\,\text{mH},
\qquad
i_1 = e^{-t}\,\text{mA},
\qquad
i_2 = 2e^{-t}\,\text{mA}
$$

b) Con $di_s/dt = -3e^{-t}\,\text{mA/s}$:

$$
v_o = 6.6667 \times 10^{-3} \cdot (-3 \times 10^{-3})\,e^{-t} = -20e^{-t}\,\mu\text{V}
$$

c) En $t = 1\,\text{s}$, $i_1 = e^{-1} = 0.367879\,\text{mA}$:

$$
w = \tfrac{1}{2} \cdot 20 \times 10^{-3} \cdot \left(0.367879 \times 10^{-3}\right)^2 = 1.35335 \times 10^{-9}\,\text{J} = 1.35335\,\text{nJ}
$$

*Verificación.*
La tensión es la misma por los dos caminos: $20\,\text{mH} \cdot (-e^{-t}\,\text{mA/s}) = -20e^{-t}\,\mu\text{V}$ y $10\,\text{mH} \cdot (-2e^{-t}\,\text{mA/s}) = -20e^{-t}\,\mu\text{V}$; además $i_1 + i_2 = 3e^{-t}\,\text{mA} = i_s$.
La netlist de la caja simula la red con $i_s$ y esas corrientes iniciales y da $L_{eq}$ y la energía en 1 s.
