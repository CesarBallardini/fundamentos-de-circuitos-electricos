*Planteo.*
En la figura 12.44, una fuente en estrella de secuencia positiva con $\mathbf{V}_{an} = 120\angle 0^\circ\,\text{V}$ (eficaces, $-$ en $n$) se une sin impedancia de línea a una carga en delta con $\mathbf{Z}_p = 2 - j3\,\Omega$ en cada rama.
Se piden la tensión de línea $\mathbf{V}_L$ y la corriente de línea $\mathbf{I}_L$, en módulo y como fasores de la fase a.

*Ecuaciones.*
Sin impedancia de línea, cada rama de la delta queda sobre una tensión de línea de la fuente.
En secuencia abc,

$$
\mathbf{V}_{ab} = \sqrt{3}\,\mathbf{V}_{an}\angle 30^\circ, \qquad \mathbf{I}_{AB} = \frac{\mathbf{V}_{ab}}{\mathbf{Z}_p}, \qquad \mathbf{I}_a = \mathbf{I}_{AB} - \mathbf{I}_{CA} = \sqrt{3}\,\mathbf{I}_{AB}\angle -30^\circ
$$

con $\mathbf{Z}_p = 3.60555\angle -56.3099^\circ\,\Omega$.

*Solución.*
$\mathbf{V}_{ab} = 207.846\angle 30^\circ\,\text{V}$, así que $V_L = 207.85\,\text{V}$.

$$
\mathbf{I}_{AB} = \frac{207.846\angle 30^\circ}{3.60555\angle -56.3099^\circ} = 57.6461\angle 86.3099^\circ\,\text{A}
$$

$$
\mathbf{I}_a = \sqrt{3} \cdot 57.6461\angle (86.3099^\circ - 30^\circ) = 99.846\angle 56.3099^\circ = 55.3846 + j83.0769\,\text{A}
$$

y $I_L = 99.846\,\text{A}$.

*Verificación.*
Equivalente en estrella: la delta pasa a $\mathbf{Z}_p/3 = 0.666667 - j1\,\Omega$ y $\mathbf{V}_{an}/(\mathbf{Z}_p/3) = 120/(0.666667 - j1) = 55.3846 + j83.0769\,\text{A}$, la misma $\mathbf{I}_a$.
LCK en el vértice A: con $\mathbf{I}_{CA} = \mathbf{I}_{AB}\angle 120^\circ = -51.6745 - j25.5503\,\text{A}$, $\mathbf{I}_{AB} - \mathbf{I}_{CA} = 55.3846 + j83.0769\,\text{A}$.
Potencia: las tres ramas disipan $3 \cdot 57.6461^2 \cdot 2 = 19\,938.5\,\text{W}$, igual a $\sqrt{3}\,V_LI_L\cos 56.3099^\circ$.
La netlist de la caja simula las tres fases.
