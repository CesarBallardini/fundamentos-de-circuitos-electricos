*Planteo.*
En la figura 7.89, la fuente de 6 V, el resistor de 2 kΩ y la llave llegan al nodo superior, del que bajan el resistor de 4 kΩ, con $v_o$ ($+$ arriba), y el capacitor de 3 mF.
La llave se abre en $t = 0$ después de estar cerrada mucho tiempo; se pide $v_o$ para $t > 0$.

*Ecuaciones.*
Con la llave cerrada, en cd, el capacitor es un circuito abierto y $v_o$ es la salida del divisor de 2 kΩ y 4 kΩ:

$$
v_o(0) = 6 \cdot \frac{4}{2 + 4}
$$

Con la llave abierta, el capacitor se descarga en el resistor de 4 kΩ:

$$
v_o(t) = v_o(0)\,e^{-t/\tau},
\qquad
\tau = 4000 \cdot 3 \times 10^{-3}
$$

*Solución.*

$$
v_o(0) = 4\,\text{V},
\qquad
\tau = 12\,\text{s},
\qquad
v_o(t) = 4e^{-t/12}\,\text{V}, \quad t > 0
$$

*Verificación.*
LCK en el nodo superior: $C\,dv_o/dt + v_o/4000 = 3 \times 10^{-3}\cdot(-\tfrac{4}{12})e^{-t/12} + 10^{-3}e^{-t/12} = 0$.
Energía: el capacitor guarda al principio $\tfrac{1}{2} \cdot 3 \times 10^{-3} \cdot 4^2 = 24\,\text{mJ}$, y el resistor disipa $\int_0^\infty (16/4000)\,e^{-t/6}\,dt = 0.004 \cdot 6 = 24\,\text{mJ}$.
