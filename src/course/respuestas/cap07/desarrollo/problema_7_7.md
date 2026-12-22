*Planteo.*
En la figura 7.87, la fuente de 12 V y el resistor de 20 kΩ llegan al nodo superior, del que baja el capacitor de 2 mF, con $v_o(t)$ ($+$ arriba).
El polo común de la llave está en ese mismo cable: en la posición $A$ conecta el nodo al resistor de 40 kΩ y en la posición $B$ al de 30 kΩ, ambos hacia la línea inferior.
La fuente sigue conectada después de la maniobra, así que no es una descarga pura sino el paso de un divisor de tensión a otro.
La llave estuvo en $A$ mucho tiempo y pasa a $B$ en $t = 0$; se pide $v_o(t)$ para $t \ge 0$.

*Ecuaciones.*
En cd el capacitor es un circuito abierto, y en cada posición $v_o$ es la salida de un divisor:

$$
v_o(0^-) = 12 \cdot \frac{40}{20 + 40},
\qquad
v_o(\infty) = 12 \cdot \frac{30}{20 + 30}
$$

Para $t > 0$, con la fuente en cortocircuito, el capacitor ve 20 kΩ en paralelo con 30 kΩ:

$$
R_{Th} = \frac{20 \cdot 30}{20 + 30}\ \text{k}\Omega,
\qquad
\tau = R_{Th}C,
\qquad
v_o(t) = v_o(\infty) + [v_o(0) - v_o(\infty)]\,e^{-t/\tau}
$$

*Solución.*

$$
v_o(0) = 8\,\text{V},
\qquad
v_o(\infty) = 7.2\,\text{V},
\qquad
R_{Th} = 12\,\text{k}\Omega,
\qquad
\tau = 12\,000 \cdot 2 \times 10^{-3} = 24\,\text{s}
$$

$$
v_o(t) = 7.2 + 0.8e^{-t/24}\,\text{V}, \quad t \ge 0
$$

*Verificación.*
LCK en el nodo superior para $t > 0$, en mA y con $e = e^{-t/24}$: la corriente que llega por el de 20 kΩ es $(12 - v_o)/20 = 0.24 - 0.04e$.
La que baja por el de 30 kΩ es $v_o/30 = 0.24 + 0.026667e$, y la del capacitor $C\,dv_o/dt = 2 \times 10^{-3} \cdot 0.8 \cdot (-1/24)\,e\ \text{A} = -0.066667e$ mA.
La suma de las dos últimas, $0.24 - 0.04e$, es igual a la que llega.
