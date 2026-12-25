*Planteo.*
En la figura 14.80, entre los bornes de la izquierda están en paralelo el capacitor de 20 µF, el resistor de 25 kΩ y la rama de las bobinas de 5 mH y 10 mH en serie.
Se piden a) $\omega_0$, $Q$ y $B$, y b) el capacitor que, en serie con el de 20 µF, duplica el ancho de banda.

*Ecuaciones.*
Las bobinas en serie suman $L = 15\,\text{mH}$, y el circuito es un RLC en paralelo:

$$
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
Q = \omega_0 RC,
\qquad
B = \frac{1}{RC}
$$

*Solución.*
a)

$$
\omega_0 = \frac{1}{\sqrt{0.015 \cdot 20 \times 10^{-6}}} = 1825.74\,\text{rad/s},
\qquad
Q = 1825.74 \cdot 25000 \cdot 20 \times 10^{-6} = 912.871,
\qquad
B = \frac{1}{25000 \cdot 20 \times 10^{-6}} = 2\,\text{rad/s}
$$

b) $B = 1/(RC)$ se duplica si la capacidad total baja a la mitad, 10 µF; un capacitor $C_s$ en serie con el de 20 µF da

$$
\frac{1}{10} = \frac{1}{20} + \frac{1}{C_s} \Rightarrow C_s = 20\,\mu\text{F}
$$

*Verificación.*
Por otra fórmula, $Q = R/(\omega_0 L) = 25000/27.3861 = 912.871$, y $\omega_0/Q = 2\,\text{rad/s}$.
En b) la resonancia también cambia, a $1/\sqrt{0.015 \cdot 10^{-5}} = 2581.99\,\text{rad/s}$, pero el ancho de banda sólo depende de $R$ y $C$: $1/(25000 \cdot 10^{-5}) = 4\,\text{rad/s}$.
El apéndice G imprime 1.5811 rad/s, 0.1976 y 8 rad/s; 5 krad/s, 20 y 250 rad/s: es la respuesta del problema 14.42, correcta para ese problema.
La netlist de la caja simula el circuito de a) y da los mismos $\omega_0$, $Q$ y $B$.
