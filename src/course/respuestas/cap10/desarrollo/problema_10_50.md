*Planteo.*
En la figura 10.95, la fuente de $5\cos 10^5 t\,\text{V}$ ($+$ arriba) llega al nodo superior $A$ por el resistor de 20 Ω; de $A$ baja el capacitor de 0.2 µF, y sale el inductor de 0.4 mH hasta el resistor de 80 Ω, que baja a la referencia y tiene la tensión $v_o$ ($+$ arriba).
Se pide $v_o$ con transformaciones de fuente.

*Ecuaciones.*
A $\omega = 10^5\,\text{rad/s}$: $1/(j\omega C) = 1/(j10^5 \cdot 0.2 \times 10^{-6}) = -j50\,\Omega$ y $j\omega L = j10^5 \cdot 0.4 \times 10^{-3} = j40\,\Omega$; la fuente es $5\angle 0^\circ\,\text{V}$.
La fuente con sus 20 Ω en serie pasa a $5/20 = 0.25\,\text{A}$ en paralelo con 20 Ω, que queda en paralelo con el capacitor:

$$
\mathbf{Z}_p = 20 \parallel (-j50) = \frac{20(-j50)}{20 - j50} = 17.2414 - j6.89655\,\Omega
$$

La fuente de 0.25 A con $\mathbf{Z}_p$ en paralelo vuelve a una fuente de tensión $0.25\,\mathbf{Z}_p$ con $\mathbf{Z}_p$ en serie, y un divisor de tensión da $\mathbf{V}_o$:

$$
\mathbf{V}_o = 0.25\,\mathbf{Z}_p\,\frac{80}{\mathbf{Z}_p + j40 + 80}
$$

*Solución.*
$0.25\,\mathbf{Z}_p = 4.31034 - j1.72414\,\text{V}$ y $\mathbf{Z}_p + j40 + 80 = 97.2414 + j33.1034\,\Omega$, así que

$$
\mathbf{V}_o = 2.7451 - j2.35294 = 3.61551\angle -40.6013^\circ\,\text{V}
$$

$$
v_o(t) = 3.616\cos(10^5 t - 40.6^\circ)\,\text{V}
$$

*Verificación.*
Análisis nodal en $A$: $\mathbf{V}_A(1/20 + 1/(-j50) + 1/(80 + j40)) = 5/20$ da $\mathbf{V}_A = 3.92157 - j0.980392\,\text{V}$, y el divisor $\mathbf{V}_A \cdot 80/(80 + j40)$ vuelve a dar $2.7451 - j2.35294\,\text{V}$.
La netlist de la caja simula el circuito y da el mismo fasor.
