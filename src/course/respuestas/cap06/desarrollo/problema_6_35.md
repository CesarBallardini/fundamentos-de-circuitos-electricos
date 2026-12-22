*Planteo.*
La corriente de un inductor pasa linealmente de 50 mA a 100 mA en 2 ms, y entre sus terminales aparecen 160 mV; se pide la inductancia.

*Ecuaciones.*
Con la corriente en rampa, $di/dt$ es constante y la tensión también:

$$
v = L\,\frac{di}{dt} = L\,\frac{\Delta i}{\Delta t}
\quad\Rightarrow\quad
L = \frac{v\,\Delta t}{\Delta i}
$$

*Solución.*
La pendiente es $\Delta i/\Delta t = 0.05/0.002 = 25\,\text{A/s}$:

$$
L = \frac{0.160}{25} = 6.4\,\text{mH}
$$

*Verificación.*
Con 6.4 mH, $v = 6.4 \times 10^{-3} \cdot 25 = 0.160\,\text{V}$, la tensión dada.
Unidades: $\text{V} \cdot \text{s}/\text{A} = \text{H}$.
