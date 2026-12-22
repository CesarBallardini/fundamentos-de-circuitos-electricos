*Planteo.*
En la figura 6.70, la fuente de 5 A (flecha hacia arriba) alimenta el nodo superior izquierdo, que tiene el resistor de 2 Ω hacia la línea inferior; de ese nodo al nodo superior derecho van, en paralelo, el resistor $R$ y el capacitor de 160 µF, y del nodo derecho baja el reactor de 4 mH.
Se busca el valor de $R$ que hace iguales las energías del capacitor y del reactor en cd.

*Ecuaciones.*
En cd el reactor es un cortocircuito (el nodo derecho queda en 0 V) y el capacitor un circuito abierto.
El capacitor tiene la tensión del nodo izquierdo, $v_C$, y la corriente del reactor es la que pasa por $R$:

$$
v_C = 5\,\frac{2R}{2 + R} = \frac{10R}{2 + R},
\qquad
i_L = \frac{v_C}{R} = \frac{10}{2 + R}
$$

La condición es $\tfrac{1}{2}Cv_C^2 = \tfrac{1}{2}Li_L^2$, y con $v_C = Ri_L$:

$$
C R^2 i_L^2 = L\,i_L^2
\quad\Rightarrow\quad
R = \sqrt{\frac{L}{C}}
$$

*Solución.*

$$
R = \sqrt{\frac{4 \times 10^{-3}}{160 \times 10^{-6}}} = \sqrt{25} = 5\,\Omega
$$

*Verificación.*
Con $R = 5\,\Omega$: $v_C = 50/7 = 7.142857\,\text{V}$ e $i_L = 10/7 = 1.428571\,\text{A}$, y

$$
w_C = \tfrac{1}{2} \cdot 160 \times 10^{-6} \cdot 7.142857^2 = 4.0816\,\text{mJ},
\qquad
w_L = \tfrac{1}{2} \cdot 4 \times 10^{-3} \cdot 1.428571^2 = 4.0816\,\text{mJ}
$$

La corriente del 2 Ω, $7.142857/2 = 3.571429\,\text{A}$, más la de $R$ suma los 5 A de la fuente.
