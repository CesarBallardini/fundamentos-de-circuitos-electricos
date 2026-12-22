*Planteo.*
En la figura 6.89, la fuente de 1 V de cd alimenta dos integradores inversores en cascada: el primero con 10 kΩ y 2 µF (salida $v_1$) y el segundo con 20 kΩ y 0.5 µF (salida $v_o$).
Los integradores se ponen en 0 V en $t = 0$.
Se pide $v_o$ en $t = 1.5\,\text{ms}$.

*Ecuaciones.*
Cada etapa da $v_{sal} = -\frac{1}{RC}\int_0^t v_{ent}\,d\tau$, con

$$
R_1C_1 = 10 \times 10^{3} \cdot 2 \times 10^{-6} = 20\,\text{ms},
\qquad
R_2C_2 = 20 \times 10^{3} \cdot 0.5 \times 10^{-6} = 10\,\text{ms}
$$

*Solución.*
La primera etapa da una rampa y la segunda una parábola:

$$
v_1 = -\frac{1}{0.02}\int_0^t 1\,d\tau = -50t\,\text{V},
\qquad
v_o = -\frac{1}{0.01}\int_0^t (-50\tau)\,d\tau = 2500t^2\,\text{V}
$$

En $t = 1.5\,\text{ms}$:

$$
v_o = 2500 \cdot \left(1.5 \times 10^{-3}\right)^2 = 5.625 \times 10^{-3}\,\text{V} = 5.625\,\text{mV}
$$

*Verificación.*
Derivando: $dv_o/dt = 5000t$, y $-v_1/(R_2C_2) = 50t/0.01 = 5000t$, la ecuación de la segunda etapa.
En 1.5 ms la primera salida vale $-75\,\text{mV}$, lejos de cualquier saturación.
La netlist de la caja simula las dos etapas con amplificadores de ganancia $10^6$ y mide el mismo valor.
