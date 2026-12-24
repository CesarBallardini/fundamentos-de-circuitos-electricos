*Planteo.*
En la figura 9.86, entre los terminales hay tres elementos en paralelo: el resistor de 240 Ω, la reactancia inductiva de $j95\,\Omega$ y la capacitiva de $-j84\,\Omega$.
Se pide la impedancia total.

*Ecuaciones.*
En paralelo se suman las admitancias:

$$
\mathbf{Y} = \frac{1}{240} + \frac{1}{j95} + \frac{1}{-j84} = \frac{1}{240} + j\left(\frac{1}{84} - \frac{1}{95}\right),
\qquad
\mathbf{Z} = \frac{1}{\mathbf{Y}}
$$

*Solución.*

$$
\mathbf{Y} = 0.00416667 + j(0.0119048 - 0.0105263) = 0.00416667 + j0.00137845 = 4.38876\angle 18.3056^\circ\,\text{mS}
$$

$$
\mathbf{Z} = \frac{1}{4.38876 \times 10^{-3}\angle 18.3056^\circ} = 227.855\angle -18.3056^\circ = 216.324 - j71.5659\,\Omega
$$

La susceptancia del capacitor supera a la del inductor (su reactancia es menor), así que el conjunto es capacitivo.

*Verificación.*
Por pasos: $j95 \parallel -j84 = \dfrac{(j95)(-j84)}{j11} = \dfrac{7980}{j11} = -j725.455\,\Omega$, y $240 \parallel -j725.455 = \dfrac{-j174\,109}{240 - j725.455} = 216.324 - j71.5659\,\Omega$, lo mismo.
El módulo, 227.855 Ω, queda por debajo del de cada elemento, como corresponde a un paralelo.
La netlist de la caja simula la red a 1 rad/s con una fuente de prueba de 1 A y da la misma impedancia.
