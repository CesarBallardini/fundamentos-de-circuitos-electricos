*Planteo.*
En la figura 7.109, la fuente de 12 V, el resistor de 2 Ω y la llave llegan al nodo superior, del que bajan el resistor de 4 Ω y el capacitor de 3 F, con $v_o$ ($+$ arriba).
a) La llave estuvo abierta mucho tiempo y se cierra en $t = 0$; b) estuvo cerrada mucho tiempo y se abre en $t = 0$.
Se pide $v_o(t)$ en cada caso.

*Ecuaciones.*
Con la llave abierta mucho tiempo, el capacitor está descargado; con la llave cerrada, en cd, $v_o$ es la salida del divisor de 2 Ω y 4 Ω, que es también la tensión de Thevenin vista por el capacitor:

$$
V_{Th} = 12 \cdot \frac{4}{2 + 4},
\qquad
R_{Th} = \frac{2 \cdot 4}{2 + 4}
$$

a) Carga desde 0 hacia $V_{Th}$ con $\tau_a = R_{Th}C$.
b) Descarga desde $V_{Th}$ en el de 4 Ω, con $\tau_b = 4C$.

*Solución.*

$$
V_{Th} = 8\,\text{V},
\qquad
R_{Th} = \frac{4}{3}\,\Omega
$$

a)

$$
\tau_a = \frac{4}{3} \cdot 3 = 4\,\text{s},
\qquad
v_o(t) = 8 - 8e^{-t/4}\,\text{V}, \quad t > 0
$$

b)

$$
\tau_b = 4 \cdot 3 = 12\,\text{s},
\qquad
v_o(t) = 8e^{-t/12}\,\text{V}, \quad t > 0
$$

*Verificación.*
a) LCK en el nodo superior, con $e = e^{-t/4}$: llega $(12 - v_o)/2 = 2 + 4e$; bajan $v_o/4 = 2 - 2e$ y $C\,dv_o/dt = 3 \cdot 2e = 6e$, que suman $2 + 4e$.
b) Energía: el capacitor guarda al principio $\tfrac{1}{2} \cdot 3 \cdot 8^2 = 96\,\text{J}$, y el de 4 Ω disipa $\int_0^\infty (64/4)\,e^{-t/6}\,dt = 16 \cdot 6 = 96\,\text{J}$.
