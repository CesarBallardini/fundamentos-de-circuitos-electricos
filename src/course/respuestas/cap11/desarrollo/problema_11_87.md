*Planteo.*
Un circuito en serie de un transmisor tiene una impedancia de módulo 3 kΩ y lleva 50 mA; la tensión en su resistencia es de 80 V.
Se pide el factor de potencia del circuito.

*Ecuaciones.*
La corriente de la serie es la del resistor, así que $R = V_R/I$; el factor de potencia es el coseno del ángulo de la impedancia:

$$
\text{fp} = \cos\theta_Z = \frac{R}{|\mathbf{Z}|}
$$

*Solución.*

$$
R = \frac{80}{0.05} = 1600\,\Omega,
\qquad
\text{fp} = \frac{1600}{3000} = 0.533333
$$

El enunciado no dice si la parte reactiva es inductiva o capacitiva, así que el fp queda sin el rótulo de atrasado o adelantado.

*Verificación.*
La reactancia es $\sqrt{3000^2 - 1600^2} = 2537.72\,\Omega$, y la tensión total, $0.05 \cdot 3000 = 150\,\text{V}$.
Por potencias: $P = I^2 R = 0.05^2 \cdot 1600 = 4\,\text{W}$ y $|\mathbf{S}| = 150 \cdot 0.05 = 7.5\,\text{VA}$; $P/|\mathbf{S}| = 0.533333$, el mismo fp.
