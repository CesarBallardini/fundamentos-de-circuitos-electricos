*Planteo.*
En la figura 9.53, la fuente $i_s = 5\cos(10t + 40^\circ)\,\text{A}$ (flecha hacia arriba) inyecta su corriente en el nodo superior, aquí $a$, del que bajan el inductor de 0.2 H y el resistor de 4 Ω (por el conductor de la izquierda) y sale el resistor de 3 Ω hacia el capacitor de 0.1 F, por el que baja $i_o$.
Se pide $i_o(t)$ en estado estable.

*Ecuaciones.*
Con $\omega = 10\,\text{rad/s}$, el inductor vale $j2\,\Omega$ y el capacitor $1/(j1) = -j1\,\Omega$.
La corriente de la fuente se reparte entre $\mathbf{Z}_a = 4 \parallel j2$ y $\mathbf{Z}_b = 3 - j1$:

$$
\mathbf{I}_o = \mathbf{I}_s\,\frac{\mathbf{Z}_a}{\mathbf{Z}_a + \mathbf{Z}_b},
\qquad
\mathbf{I}_s = 5\angle 40^\circ\,\text{A}
$$

*Solución.*
$\mathbf{Z}_a = j8/(4 + j2) = 0.8 + j1.6 = 1.78885\angle 63.4349^\circ\,\Omega$ y $\mathbf{Z}_a + \mathbf{Z}_b = 3.8 + j0.6 = 3.84708\angle 8.97263^\circ\,\Omega$:

$$
\mathbf{I}_o = 5\angle 40^\circ \cdot \frac{1.78885\angle 63.4349^\circ}{3.84708\angle 8.97263^\circ} = 2.32495\angle 94.4623^\circ\,\text{A}
$$

$$
i_o(t) = 2.325\cos(10t + 94.46^\circ)\,\text{A}
$$

*Verificación.*
Con la tensión del nodo, $\mathbf{V}_a = \mathbf{I}_s(\mathbf{Z}_a \parallel \mathbf{Z}_b) = 7.35215\angle 76.0274^\circ\,\text{V}$: la LCK en $a$ da $\mathbf{V}_a/4 + \mathbf{V}_a/(j2) + \mathbf{V}_a/(3 - j1) = 3.83022 + j3.21394 = 5\angle 40^\circ\,\text{A}$, la corriente de la fuente, y $\mathbf{V}_a/(3 - j1) = 2.32495\angle 94.4623^\circ\,\text{A}$ es $\mathbf{I}_o$.
La netlist de la caja simula el circuito a 10 rad/s y da el mismo fasor.
