*Planteo.*
En el esquema, la fuente $v = 100\cos(60t + 20^\circ)\,\text{V}$ alimenta el resistor de 40 kΩ y el capacitor de 50 µF en paralelo; $i_R$ e $i_C$ bajan por cada rama.
Se piden las dos corrientes de estado estable.

*Ecuaciones.*
Las dos ramas tienen la tensión de la fuente, $\mathbf{V} = 100\angle 20^\circ\,\text{V}$, con $\omega = 60\,\text{rad/s}$:

$$
\mathbf{I}_R = \frac{\mathbf{V}}{R},
\qquad
\mathbf{I}_C = j\omega C\,\mathbf{V},
\qquad
\omega C = 60 \cdot 50 \times 10^{-6} = 3 \times 10^{-3}\,\text{S}
$$

*Solución.*

$$
\mathbf{I}_R = \frac{100\angle 20^\circ}{40\,000} = 2.5\angle 20^\circ\,\text{mA},
\qquad
i_R(t) = 2.5\cos(60t + 20^\circ)\,\text{mA}
$$

$$
\mathbf{I}_C = (3 \times 10^{-3}\angle 90^\circ)(100\angle 20^\circ) = 0.3\angle 110^\circ\,\text{A},
\qquad
i_C(t) = 0.3\cos(60t + 110^\circ)\,\text{A}
$$

*Verificación.*
En el tiempo, $C\,dv/dt = 50 \times 10^{-6} \cdot (-6000)\operatorname{sen}(60t + 20^\circ) = -0.3\operatorname{sen}(60t + 20^\circ) = 0.3\cos(60t + 110^\circ)\,\text{A}$.
La netlist de la caja mide cada rama con una fuente de 0 V en serie y da los mismos fasores; la fuente entrega su suma, $0.30001\angle 109.52^\circ\,\text{A}$, dominada por el capacitor.
