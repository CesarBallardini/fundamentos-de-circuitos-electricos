*Planteo.*
En la figura 14.84, la fuente $V_s$ llega por el resistor de 30 kΩ a un nodo del que bajan, en paralelo, el capacitor de 50 µF, la bobina de 10 mH y el resistor de 50 kΩ.
Se piden $\omega_0$, $B$ y $Q$ vistos desde la tensión de la bobina.

*Ecuaciones.*
Vista desde la bobina y el capacitor, la fuente con sus dos resistores equivale a su Thevenin, con la resistencia

$$
R = 30\,\text{k}\Omega \parallel 50\,\text{k}\Omega = \frac{30 \cdot 50}{80}\,\text{k}\Omega = 18.75\,\text{k}\Omega
$$

que al pasar a Norton queda en paralelo con $L$ y $C$: un RLC en paralelo, con

$$
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
B = \frac{1}{RC},
\qquad
Q = \frac{\omega_0}{B}
$$

*Solución.*

$$
\omega_0 = \frac{1}{\sqrt{0.01 \cdot 50 \times 10^{-6}}} = 1414.21\,\text{rad/s},
\qquad
B = \frac{1}{18750 \cdot 50 \times 10^{-6}} = 1.06667\,\text{rad/s},
\qquad
Q = \frac{1414.21}{1.06667} = 1325.83
$$

*Verificación.*
Por otra fórmula, $Q = R/(\omega_0 L) = 18750/14.1421 = 1325.83$.
Caso límite: sin el resistor de 50 kΩ la resistencia vista sería 30 kΩ y $B$ bajaría a $1/(30000 \cdot 5 \times 10^{-5}) = 0.666667\,\text{rad/s}$.
El apéndice G imprime $j\omega/(2(1 + j\omega)^2)$ y 0.25: es la respuesta del problema 14.46, correcta para ese problema.
La netlist de la caja simula el circuito y da los mismos $\omega_0$, $B$ y $Q$.
