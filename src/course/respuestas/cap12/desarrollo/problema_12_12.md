*Planteo.*
En la figura 12.45, una fuente en estrella con $110\angle 0^\circ$, $110\angle -120^\circ$ y $110\angle 120^\circ\,\text{V}$ (eficaces, secuencia abc, $-$ en $n$) alimenta sin impedancia de línea una delta con $\mathbf{Z}_\Delta = 60\angle 45^\circ\,\Omega$ en cada rama.
Se piden las corrientes de línea $\mathbf{I}_a$, $\mathbf{I}_b$ e $\mathbf{I}_c$, de la fuente a la carga.

*Ecuaciones.*
La delta balanceada equivale a una estrella de $\mathbf{Z}_\Delta/3 = 20\angle 45^\circ\,\Omega$ por fase; con los neutros al mismo potencial,

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_\Delta/3}, \qquad \mathbf{I}_b = \mathbf{I}_a\angle -120^\circ, \qquad \mathbf{I}_c = \mathbf{I}_a\angle 120^\circ
$$

*Solución.*

$$
\mathbf{I}_a = \frac{110\angle 0^\circ}{20\angle 45^\circ} = 5.5\angle -45^\circ = 3.88909 - j3.88909\,\text{A}
$$

$$
\mathbf{I}_b = 5.5\angle -165^\circ\,\text{A}, \qquad \mathbf{I}_c = 5.5\angle 75^\circ\,\text{A}
$$

*Verificación.*
Por la delta, sin pasar a estrella: $\mathbf{V}_{AB} = \sqrt{3} \cdot 110\angle 30^\circ = 190.526\angle 30^\circ\,\text{V}$, $\mathbf{I}_{AB} = 190.526\angle 30^\circ/(60\angle 45^\circ) = 3.17543\angle -15^\circ\,\text{A}$ e $\mathbf{I}_a = \sqrt{3}\,\mathbf{I}_{AB}\angle -30^\circ = 5.5\angle -45^\circ\,\text{A}$.
Potencia: $3 \cdot 110 \cdot 5.5 \cos 45^\circ = 1283.40\,\text{W}$ entregados, y $3 \cdot 3.17543^2 \cdot 60\cos 45^\circ = 1283.40\,\text{W}$ en las ramas de la delta.
La netlist de la caja simula la delta.
