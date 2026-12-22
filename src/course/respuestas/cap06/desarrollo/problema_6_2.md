*Planteo.*
Un capacitor de 20 µF almacena la energía $w(t) = 10\cos^2 377t\,\text{J}$; se pide la corriente que lo recorre.
Primero se obtiene la tensión a partir de la energía y luego se deriva; se usa la convención pasiva.

*Ecuaciones.*

$$
w = \frac{1}{2}Cv^2, \qquad i = C\,\frac{dv}{dt}
$$

*Solución.*
De la energía,

$$
v^2 = \frac{2w}{C} = \frac{20\cos^2 377t}{20 \times 10^{-6}} = 10^6\cos^2 377t
\quad\Rightarrow\quad
v = \pm 1000\cos 377t\,\text{V}
$$

La energía no fija el signo de $v$; se toma el positivo, $v = 1000\cos 377t\,\text{V}$.
La corriente es

$$
i = 20 \times 10^{-6} \cdot 1000 \cdot (-377\sin 377t) = -7.54\sin 377t\,\text{A}
$$

Con $v = -1000\cos 377t\,\text{V}$ la corriente sería $+7.54\sin 377t\,\text{A}$.

*Verificación.*
La potencia $p = vi = -7540\cos 377t\,\sin 377t\,\text{W}$ tiene que ser la derivada de la energía: $dw/dt = 10 \cdot 2\cos 377t \cdot (-377\sin 377t) = -7540\cos 377t\,\sin 377t\,\text{W}$, igual.
Unidades: $\text{F} \cdot \text{V} \cdot \text{s}^{-1} = \text{C/s} = \text{A}$.
