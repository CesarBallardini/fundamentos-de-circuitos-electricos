*Planteo.*
En la figura 7.86, la fuente de 24 V, la llave y el resistor de 10 kΩ llegan al nodo superior, del que bajan el resistor de 2 kΩ y el capacitor de 40 µF, con $v(t)$ ($+$ arriba).
La llave estuvo cerrada mucho tiempo y se abre en $t = 0$; se pide $v(t)$ para $t \ge 0$.

*Ecuaciones.*
Con la llave cerrada, en cd, el capacitor es un circuito abierto y la tensión del nodo es la del divisor de 10 kΩ y 2 kΩ:

$$
v(0^-) = 24 \cdot \frac{2}{10 + 2}
$$

La tensión del capacitor no salta.
Con la llave abierta, el capacitor se descarga solo en el resistor de 2 kΩ:

$$
v(t) = v(0)\,e^{-t/\tau},
\qquad
\tau = 2000 \cdot 40 \times 10^{-6}
$$

*Solución.*

$$
v(0) = 4\,\text{V},
\qquad
\tau = 0.08\,\text{s},
\qquad
v(t) = 4e^{-12.5t}\,\text{V}, \quad t \ge 0
$$

*Verificación.*
LCK en el nodo superior para $t > 0$: $C\,dv/dt + v/2000 = 40 \times 10^{-6} \cdot (-50e^{-12.5t}) + 2 \times 10^{-3}e^{-12.5t} = 0$.
Energía: el capacitor guarda al principio $\tfrac{1}{2} \cdot 40 \times 10^{-6} \cdot 4^2 = 0.32\,\text{mJ}$, y el resistor disipa $\int_0^\infty (16/2000)\,e^{-25t}\,dt = 0.008/25 = 0.32\,\text{mJ}$.
