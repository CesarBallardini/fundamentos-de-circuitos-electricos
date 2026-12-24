*Planteo.*
Por un capacitor de 2 µF circula $i = 4\operatorname{sen}(10^6 t + 25^\circ)\,\text{A}$; se pide su tensión instantánea, con la convención pasiva de signos.

*Ecuaciones.*
Con $\omega = 10^6\,\text{rad/s}$, la corriente en coseno es $4\cos(10^6 t - 65^\circ)$, de fasor $\mathbf{I} = 4\angle -65^\circ\,\text{A}$, y

$$
\mathbf{V} = \frac{\mathbf{I}}{j\omega C},
\qquad
\omega C = 10^6 \cdot 2 \times 10^{-6} = 2\,\text{S}
$$

*Solución.*

$$
\mathbf{V} = \frac{4\angle -65^\circ}{2\angle 90^\circ} = 2\angle -155^\circ\,\text{V},
\qquad
v(t) = 2\cos(10^6 t - 155^\circ)\,\text{V}
$$

La tensión se atrasa $90^\circ$ respecto de la corriente.

*Verificación.*
En el tiempo, $C\,dv/dt = 2 \times 10^{-6} \cdot (-2 \times 10^6)\operatorname{sen}(10^6 t - 155^\circ) = -4\operatorname{sen}(10^6 t - 155^\circ) = 4\operatorname{sen}(10^6 t + 25^\circ)$, la corriente dada.
