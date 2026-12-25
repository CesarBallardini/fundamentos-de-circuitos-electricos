*Planteo.*
En la figura 11.37, la fuente $v_s = 8\cos(2t - 40^\circ)\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 1 Ω, el nodo superior del centro, del que baja el inductor de 3 H; de ese nodo, el resistor de 2 Ω lleva al capacitor de 0.25 F, que baja al nodo inferior.
Se pide la potencia promedio de cada elemento pasivo; el fasor de la fuente es de pico, $\mathbf{V}_s = 8\angle -40^\circ\,\text{V}$.

*Ecuaciones.*
A $\omega = 2\,\text{rad/s}$: $j\omega L = j6\,\Omega$ y $1/(j\omega C) = 1/(j0.5) = -j2\,\Omega$.
La rama derecha vale $2 - j2\,\Omega$ y queda en paralelo con el inductor:

$$
\mathbf{Z}_p = j6 \parallel (2 - j2) = \frac{j6(2 - j2)}{2 + j4} = 3.6 - j1.2\,\Omega
$$

Con $\mathbf{Z} = 1 + \mathbf{Z}_p = 4.6 - j1.2\,\Omega$: $\mathbf{I}_1 = \mathbf{V}_s/\mathbf{Z}$ por el resistor de 1 Ω, $\mathbf{V} = \mathbf{I}_1\mathbf{Z}_p$ en el nodo central e $\mathbf{I}_2 = \mathbf{V}/(2 - j2)$ por el resistor de 2 Ω y el capacitor.

*Solución.*

$$
\mathbf{I}_1 = \frac{8\angle -40^\circ}{4.75395\angle -14.6209^\circ} = 1.68281\angle -25.3791^\circ\,\text{A}
$$

$$
\mathbf{V} = 6.38583\angle -43.8141^\circ\,\text{V},
\qquad
\mathbf{I}_2 = 2.25773\angle 1.18593^\circ\,\text{A}
$$

$$
P_{1\,\Omega} = \tfrac{1}{2} \cdot 1.68281^2 \cdot 1 = 1.41593\,\text{W},
\qquad
P_{2\,\Omega} = \tfrac{1}{2} \cdot 2.25773^2 \cdot 2 = 5.09735\,\text{W}
$$

El inductor de 3 H y el capacitor de 0.25 F absorben $P = 0$.

*Verificación.*
La fuente entrega $\tfrac{1}{2}\mathbf{V}_s\mathbf{I}_1^* = 6.51327 - j1.69912\,\text{VA}$; la parte real es $1.41593 + 5.09735 = 6.51327\,\text{W}$.
La parte reactiva es la suma de la del inductor, $\tfrac{1}{2}|\mathbf{V}|^2/6 = 3.39823\,\text{VAR}$, y la del capacitor, $-\tfrac{1}{2} \cdot 2.25773^2 \cdot 2 = -5.09735\,\text{VAR}$.
La netlist de la caja simula el circuito y da las mismas potencias.
