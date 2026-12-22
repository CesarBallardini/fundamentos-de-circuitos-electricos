*Planteo.*
En la figura 7.139, la fuente de corriente $i_s$ (flecha hacia arriba) entrega su corriente a un paralelo del capacitor de 2 µF y el resistor de 50 kΩ, que la lleva a la entrada inversora del amplificador operacional; el resistor de 10 kΩ une esa entrada con la salida $v_o$, y la entrada no inversora va a tierra.
Se pide $v_o(t)$ para $t > 0$ con $i_s = 10u(t)\,\mu\text{A}$ y el capacitor descargado.

*Ecuaciones.*
La entrada inversora es una tierra virtual y no toma corriente.
Toda la corriente de la fuente de corriente atraviesa el paralelo RC, cualquiera sea el reparto entre el capacitor y el resistor, y sale por el de 10 kΩ:

$$
i_s = \frac{0 - v_o}{10\,\text{k}\Omega}
$$

El paralelo RC sólo fija la tensión del nodo de la fuente, que es $i_s \cdot 50\,\text{k}\Omega$ en régimen y sube con $\tau = 50 \times 10^3 \cdot 2 \times 10^{-6} = 0.1\,\text{s}$; no interviene en $v_o$.

*Solución.*

$$
v_o(t) = -10 \times 10^3 \cdot 10 \times 10^{-6} = -0.1\,\text{V}, \quad t > 0
$$

La salida salta a $-0.1\,\text{V}$ en $t = 0^+$, sin transitorio.

*Verificación.*
La tensión del nodo de la fuente es $0.5(1 - e^{-10t})\,\text{V}$; la corriente del resistor de 50 kΩ es $10(1 - e^{-10t})\,\mu\text{A}$ y la del capacitor $2 \times 10^{-6} \cdot 5e^{-10t} = 10e^{-10t}\,\mu\text{A}$, cuya suma es $10\,\mu\text{A}$ en todo instante: la corriente que llega a la tierra virtual no depende de $t$.
