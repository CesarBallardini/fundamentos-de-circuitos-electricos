*Planteo.*
En la figura 11.84, la fuente $v_s = 4\cos 10^4 t\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 100 kΩ, el nodo $b$, del que baja el capacitor de 1 nF; $b$ va a la entrada no inversora de un seguidor de tensión (salida unida a la entrada inversora), cuya salida $o$ alimenta el resistor de 50 kΩ.
Se pide la potencia promedio en el resistor de 50 kΩ.
Se usan fasores eficaces: $\mathbf{V}_s = 4/\sqrt{2} = 2.82843\angle 0^\circ\,\text{V}$.

*Ecuaciones.*
El seguidor ideal no toma corriente de $b$, así que el resistor y el capacitor forman un divisor sin carga, y la salida copia $\mathbf{V}_b$:

$$
\mathbf{V}_o = \mathbf{V}_b = \frac{\mathbf{V}_s}{1 + j\omega RC},
\qquad
P = \frac{V_{o,rms}^2}{50\,\text{k}\Omega}
$$

*Solución.*
$\omega RC = 10^4 \cdot 10^5 \cdot 10^{-9} = 1$, así que

$$
\mathbf{V}_o = \frac{2.82843}{1 + j} = 2\angle -45^\circ\,\text{V}\ \text{rms},
\qquad
P = \frac{2^2}{50000} = 80\,\mu\text{W}
$$

*Verificación.*
Con amplitudes de pico, $|\mathbf{V}_o| = 4/\sqrt{2} = 2.82843\,\text{V}$ de pico y $P = \tfrac{1}{2} \cdot 2.82843^2/50000 = 80\,\mu\text{W}$, el mismo valor.
Caso límite: a frecuencia nula el capacitor no actúa y $P = \tfrac{1}{2} \cdot 4^2/50000 = 160\,\mu\text{W}$; con $\omega RC = 1$ el divisor reduce $|\mathbf{V}_o|^2$ a la mitad, de ahí los 80 µW.
La potencia la entrega el amplificador, no la fuente: la red RC no carga al seguidor.
La netlist de la caja simula el circuito (con el seguidor como fuente controlada de gran ganancia) y da la misma potencia.
