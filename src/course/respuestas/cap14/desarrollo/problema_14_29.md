*Planteo.*
En la figura 14.77, la fuente $v_s = 20\cos(at)\,\text{V}$ llega por el resistor de 12 kΩ a un nodo del que bajan, en paralelo, el resistor de 45 kΩ, el capacitor de 1 µF y la bobina de 60 mH.
Se piden $\omega_0$, $Q$ y $B$ vistos desde el capacitor.

*Ecuaciones.*
Vista desde el capacitor y la bobina, la fuente con sus dos resistores equivale a su Thevenin: una fuente $v_s \cdot 45/57$ con la resistencia

$$
R = 12\,\text{k}\Omega \parallel 45\,\text{k}\Omega = \frac{12 \cdot 45}{57}\,\text{k}\Omega = 9473.68\,\Omega
$$

Al pasar ese Thevenin a Norton, $R$ queda en paralelo con $L$ y $C$: un RLC en paralelo, con

$$
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
Q = \omega_0 RC,
\qquad
B = \frac{1}{RC}
$$

*Solución.*

$$
\omega_0 = \frac{1}{\sqrt{0.06 \cdot 10^{-6}}} = 4082.48\,\text{rad/s},
\qquad
Q = 4082.48 \cdot 9473.68 \cdot 10^{-6} = 38.6762,
\qquad
B = \frac{1}{9473.68 \cdot 10^{-6}} = 105.556\,\text{rad/s}
$$

La pulsación $a$ de la fuente no interviene: $\omega_0$, $Q$ y $B$ son propios del circuito.

*Verificación.*
Por otra fórmula del RLC en paralelo, $Q = R/(\omega_0 L) = 9473.68/244.949 = 38.6762$, y $\omega_0/Q = 4082.48/38.6762 = 105.556\,\text{rad/s}$, el mismo $B$.
Caso límite: si no estuviera el resistor de 45 kΩ, la resistencia vista sería 12 kΩ y $Q$ subiría a $4082.48 \cdot 0.012 = 48.99$; el resistor en paralelo amortigua el circuito.
La netlist de la caja simula la red y da los mismos $\omega_0$, $Q$ y $B$.
