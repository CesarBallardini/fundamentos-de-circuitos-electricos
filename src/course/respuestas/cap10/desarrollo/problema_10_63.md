*Planteo.*
En la figura 10.106, la fuente de $4\cos(200t + 30^\circ)\,\text{A}$ (flecha hacia arriba), el inductor de 10 H y el resistor de 2 kΩ están en paralelo; de su nodo superior sale el capacitor de 5 µF hasta el terminal $a$, y el inferior es $b$.
Se pide el equivalente de Norton en $a$-$b$.

*Ecuaciones.*
A $\omega = 200\,\text{rad/s}$: $j\omega L = j2000\,\Omega$, $1/(j\omega C) = 1/(j200 \cdot 5 \times 10^{-6}) = -j1000\,\Omega$, y la fuente es $4\angle 30^\circ\,\text{A}$.
El paralelo del inductor y el resistor vale

$$
\mathbf{Z}_p = j2000 \parallel 2000 = \frac{j4 \times 10^6}{2000 + j2000} = 1000 + j1000\,\Omega
$$

Con la fuente abierta, $\mathbf{Z}_N = \mathbf{Z}_p - j1000$; con $a$-$b$ en corto, la corriente de la fuente se reparte entre $\mathbf{Z}_p$ y el capacitor:

$$
\mathbf{I}_N = 4\angle 30^\circ\,\frac{\mathbf{Z}_p}{\mathbf{Z}_p - j1000}
$$

*Solución.*
$\mathbf{Z}_N = 1000 + j1000 - j1000 = 1000\,\Omega$: la reactancia del capacitor cancela la parte inductiva del paralelo.

$$
\mathbf{I}_N = 4\angle 30^\circ\,\frac{1000 + j1000}{1000} = 4\angle 30^\circ \cdot 1.41421\angle 45^\circ = 1.4641 + j5.4641 = 5.65685\angle 75^\circ\,\text{A}
$$

*Verificación.*
Por Thevenin: a circuito abierto no pasa corriente por el capacitor y $\mathbf{V}_{Th} = 4\angle 30^\circ\,\mathbf{Z}_p = 5656.85\angle 75^\circ\,\text{V}$; $\mathbf{V}_{Th}/\mathbf{Z}_N = 5.65685\angle 75^\circ\,\text{A}$, igual a $\mathbf{I}_N$.
En el dominio del tiempo, $i_N(t) = 5.657\cos(200t + 75^\circ)\,\text{A}$.
La netlist de la caja simula el circuito.
