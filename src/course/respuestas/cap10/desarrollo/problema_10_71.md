*Planteo.*
En la figura 10.114, la fuente de $8\cos(2t + 30^\circ)\,\text{V}$ ($+$ arriba) va a la entrada no inversora del amplificador operacional.
Entre la entrada inversora y la salida están en paralelo el capacitor de 0.5 µF y el resistor de 10 kΩ, y de la entrada inversora baja el resistor de 2 kΩ a la referencia; $v_o$ se toma en la salida.
Se pide $v_o$.

*Ecuaciones.*
A $\omega = 2\,\text{rad/s}$ el capacitor vale $1/(j2 \cdot 0.5 \times 10^{-6}) = -j10^6\,\Omega$, y la realimentación

$$
\mathbf{Z}_f = 10\,\text{k} \parallel (-j10^6) = 9999 - j99.99\,\Omega
$$

Es un amplificador no inversor:

$$
\mathbf{V}_o = \left(1 + \frac{\mathbf{Z}_f}{2\,\text{k}}\right)\mathbf{V}_s, \qquad \mathbf{V}_s = 8\angle 30^\circ = 6.9282 + j4\,\text{V}
$$

*Solución.*
$1 + \mathbf{Z}_f/2\,\text{k} = 5.9995 - j0.049995 = 5.99971\angle -0.477446^\circ$, y

$$
\mathbf{V}_o = 5.99971\angle -0.477446^\circ \cdot 8\angle 30^\circ = 41.7657 + j23.6516 = 47.9977\angle 29.5226^\circ\,\text{V}
$$

$$
v_o(t) = 48\cos(2t + 29.52^\circ)\,\text{V}
$$

*Verificación.*
Caso límite: a 2 rad/s la reactancia del capacitor (1 MΩ) es cien veces la de los 10 kΩ, así que la ganancia queda cerca de la del no inversor resistivo, $1 + 10/2 = 6$, y $\mathbf{V}_o \approx 48\angle 30^\circ\,\text{V}$.
La forma $1 + (R_f/R_1)/(1 + j\omega R_fC) = 1 + 5/(1 + j0.01)$ da exactamente el mismo fasor.
La netlist de la caja simula el circuito.
