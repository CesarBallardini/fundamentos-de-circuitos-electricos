*Planteo.*
En la figura 7.93, el resistor $R$ y el inductor $L$ están en paralelo; $v$ es la tensión del inductor, con el $+$ arriba, e $i$ circula por el cable superior desde el inductor hacia el resistor, así que la corriente del inductor sube por él y vale también $i$.
Se dan $v = 20e^{-1000t}\,\text{V}$ e $i = 4e^{-1000t}\,\text{mA}$ para $t > 0$; se piden $R$, $L$, $\tau$ y la energía disipada en el resistor entre 0 y 0.5 ms.

*Ecuaciones.*

$$
R = \frac{v}{i},
\qquad
\tau = \frac{L}{R},
\qquad
w = \int_0^{0.5\,\text{ms}} v\,i\,dt
$$

*Solución.*

$$
R = \frac{20}{4 \times 10^{-3}} = 5\,\text{k}\Omega,
\qquad
\tau = \frac{1}{1000} = 1\,\text{ms},
\qquad
L = R\tau = 5000 \cdot 10^{-3} = 5\,\text{H}
$$

La potencia del resistor es $v\,i = 80e^{-2000t}\,\text{mW}$:

$$
w = 80 \times 10^{-3} \cdot \frac{1 - e^{-2000 \cdot 0.0005}}{2000} = 40\,\mu\text{J} \cdot (1 - e^{-1}) = 25.285\,\mu\text{J}
$$

*Verificación.*
La corriente que entra al inductor por su terminal $+$ es $-i$, y $L\,d(-i)/dt = 5 \cdot 4 \times 10^{-3} \cdot 1000\,e^{-1000t} = 20e^{-1000t}\,\text{V}$, que es la $v$ dada.
La energía inicial del inductor es $\tfrac{1}{2} \cdot 5 \cdot (4 \times 10^{-3})^2 = 40\,\mu\text{J}$; en $t = 0.5\,\text{ms}$ le quedan $40e^{-1} = 14.715\,\mu\text{J}$, y la diferencia, 25.285 µJ, es la que disipó el resistor.
La netlist de la caja de código simula el paralelo con los valores hallados y mide la misma integral.
