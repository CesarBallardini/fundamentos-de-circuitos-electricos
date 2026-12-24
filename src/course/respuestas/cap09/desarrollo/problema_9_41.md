*Planteo.*
En la figura 9.48, la fuente $10\cos t\,\text{V}$ alimenta, a través del resistor superior de 1 Ω, un nodo del que bajan dos ramas: el resistor de 1 Ω en serie con el inductor de 1 H, y el capacitor de 1 F, cuya tensión es $v(t)$ con el $+$ arriba.
Se pide $v(t)$ en estado estable.

*Ecuaciones.*
Con $\omega = 1\,\text{rad/s}$, el inductor vale $j1\,\Omega$ y el capacitor $-j1\,\Omega$.
Las dos ramas en paralelo forman

$$
\mathbf{Z}_p = (1 + j) \parallel (-j) = \frac{(1 + j)(-j)}{1 + j - j} = 1 - j\,\Omega
$$

y $v$ sale del divisor de tensión entre el resistor superior y $\mathbf{Z}_p$:

$$
\mathbf{V} = 10\,\frac{\mathbf{Z}_p}{1 + \mathbf{Z}_p}
$$

*Solución.*

$$
\mathbf{V} = \frac{10(1 - j)}{2 - j} = \frac{10(1 - j)(2 + j)}{5} = 6 - j2 = 6.3246\angle -18.43^\circ\,\text{V}
$$

$$
v(t) = 6.325\cos(t - 18.43^\circ)\,\text{V}
$$

*Verificación.*
LCK en el nodo de $v$: la corriente que llega por el resistor superior es $(10 - \mathbf{V})/1 = 4 + j2\,\text{A}$; la rama RL lleva $\mathbf{V}/(1 + j) = 2 - j4\,\text{A}$ y el capacitor $\mathbf{V}/(-j) = 2 + j6\,\text{A}$, que suman $4 + j2\,\text{A}$.
La netlist de la caja simula el circuito a 1 rad/s y da el mismo fasor.
