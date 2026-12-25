*Planteo.*
En la figura 12.51, una fuente en delta de 210 V eficaces ($\mathbf{V}_{ab} = 210\angle 0^\circ$, $\mathbf{V}_{bc} = 210\angle -120^\circ$, $\mathbf{V}_{ca} = 210\angle 120^\circ\,\text{V}$, secuencia abc) alimenta sin impedancia de línea una delta con $\mathbf{Z}_L = 12 + j9\,\Omega$ por rama.
Se piden las corrientes de fase $\mathbf{I}_{AB}$, $\mathbf{I}_{BC}$, $\mathbf{I}_{CA}$ (con las flechas de la figura) y las de línea $\mathbf{I}_a$, $\mathbf{I}_b$, $\mathbf{I}_c$.

*Ecuaciones.*
Cada rama de la carga recibe la tensión de línea de la fuente:

$$
\mathbf{I}_{AB} = \frac{\mathbf{V}_{ab}}{\mathbf{Z}_L}, \qquad \mathbf{Z}_L = 15\angle 36.8699^\circ\,\Omega
$$

y la LCK en los vértices: $\mathbf{I}_a = \mathbf{I}_{AB} - \mathbf{I}_{CA}$, $\mathbf{I}_b = \mathbf{I}_{BC} - \mathbf{I}_{AB}$, $\mathbf{I}_c = \mathbf{I}_{CA} - \mathbf{I}_{BC}$.

*Solución.*

$$
\mathbf{I}_{AB} = \frac{210\angle 0^\circ}{15\angle 36.8699^\circ} = 14\angle -36.8699^\circ = 11.2 - j8.4\,\text{A}
$$

$\mathbf{I}_{BC} = 14\angle -156.87^\circ\,\text{A}$ e $\mathbf{I}_{CA} = 14\angle 83.13^\circ\,\text{A}$.

$$
\mathbf{I}_a = 24.2487\angle -66.8699^\circ\,\text{A}, \qquad \mathbf{I}_b = 24.249\angle 173.13^\circ\,\text{A}, \qquad \mathbf{I}_c = 24.249\angle 53.13^\circ\,\text{A}
$$

*Verificación.*
En forma rectangular, $\mathbf{I}_a = 9.52539 - j22.2995$, $\mathbf{I}_b = -24.0746 + j2.90052$ e $\mathbf{I}_c = 14.5492 + j19.3990\,\text{A}$ suman cero, y $|\mathbf{I}_a| = \sqrt{3} \cdot 14\,\text{A}$.
Potencia: las ramas disipan $3 \cdot 14^2 \cdot 12 = 7056\,\text{W}$, igual a $\sqrt{3} \cdot 210 \cdot 24.2487 \cdot 0.8$.
La netlist de la caja simula las dos deltas.
