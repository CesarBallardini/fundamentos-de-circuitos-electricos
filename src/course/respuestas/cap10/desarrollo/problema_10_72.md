*Planteo.*
En la figura 10.115, la fuente $v_s = 4\cos 10^4 t\,\text{V}$ ($+$ arriba) llega por el resistor de 50 kΩ al nodo $A$, del que baja el capacitor de 1 nF y que va a la entrada no inversora de un seguidor de tensión (la salida unida a la entrada inversora).
De la salida baja el resistor de 100 kΩ, con $i_o$ hacia abajo.
Se pide $i_o(t)$.

*Ecuaciones.*
A $\omega = 10^4\,\text{rad/s}$ el capacitor vale $1/(j10^4 \cdot 10^{-9}) = -j10^5\,\Omega$.
La entrada no inversora no toma corriente, así que el RC es un divisor de tensión sin carga, y el seguidor copia $\mathbf{V}_A$ en la salida:

$$
\mathbf{V}_A = 4\,\frac{-j10^5}{50\,\text{k} - j10^5},
\qquad
\mathbf{I}_o = \frac{\mathbf{V}_A}{100\,\text{k}}
$$

*Solución.*

$$
\mathbf{V}_A = \frac{4}{1 + j0.5} = 3.2 - j1.6 = 3.57771\angle -26.5651^\circ\,\text{V}
$$

$$
\mathbf{I}_o = 32 - j16\,\mu\text{A} = 35.7771\angle -26.5651^\circ\,\mu\text{A},
\qquad
i_o(t) = 35.78\cos(10^4 t - 26.57^\circ)\,\mu\text{A}
$$

*Verificación.*
El RC es un pasabajos de constante $RC = 50\,\text{k} \cdot 1\,\text{nF} = 50\,\mu\text{s}$; a $\omega = 10^4\,\text{rad/s}$, $\omega RC = 0.5$, el módulo es $1/\sqrt{1.25} = 0.894427$ y la fase $-\arctan 0.5 = -26.5651^\circ$, que dan $4 \cdot 0.894427 = 3.57771\,\text{V}$.
La corriente de los 100 kΩ la entrega el amplificador, no la red RC, y por eso no altera el divisor.
La netlist de la caja simula el circuito.
