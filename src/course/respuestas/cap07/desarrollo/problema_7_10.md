*Planteo.*
En la figura 7.90, la fuente de 36 V, la llave y el resistor de 9 kΩ llegan al nodo superior, del que bajan el resistor de 3 kΩ y el capacitor de 20 µF, con $v_o$ ($+$ arriba).
La llave se abre en $t = 0$ después de estar cerrada mucho tiempo.
Se piden $v_o(t)$ para $t > 0$ y el tiempo en que la tensión del capacitor baja a un tercio de su valor en $t = 0$.

*Ecuaciones.*
Con la llave cerrada, en cd, el capacitor es un circuito abierto:

$$
v_o(0) = 36 \cdot \frac{3}{9 + 3}
$$

Con la llave abierta, el capacitor se descarga en 3 kΩ, con $\tau = 3000 \cdot 20 \times 10^{-6}$.
La tensión vale un tercio de la inicial cuando $e^{-t/\tau} = 1/3$, es decir, en $t = \tau \ln 3$.

*Solución.*

$$
v_o(0) = 9\,\text{V},
\qquad
\tau = 60\,\text{ms},
\qquad
v_o(t) = 9e^{-16.67t}\,\text{V}, \quad t > 0
$$

$$
t_{1/3} = 0.06 \ln 3 = 65.917\,\text{ms}
$$

*Verificación.*
$9e^{-0.065917/0.06} = 9 \cdot 0.33333 = 3.0000\,\text{V}$.
LCK en el nodo superior: $C\,dv_o/dt + v_o/3000 = 20 \times 10^{-6} \cdot (-150e^{-t/0.06}) + 3 \times 10^{-3}e^{-t/0.06} = 0$.
