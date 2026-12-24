*Planteo.*
En la figura 10.105, la fuente de $12\cos t\,\text{V}$ ($+$ arriba) llega por el resistor de 4 Ω, con $i_o$ hacia la derecha, al nodo $A$, del que baja el capacitor de 1/4 F.
De $A$ al nodo $B$ van el inductor de 2 H y, por arriba, la fuente controlada $3i_o$ con la flecha de $A$ hacia $B$; de $B$ bajan el capacitor de 1/8 F y el resistor de 2 Ω con $v_o$ ($+$ arriba).
Se pide $v_o$ con el teorema de Thevenin aplicado al resistor de 2 Ω.

*Ecuaciones.*
A $\omega = 1\,\text{rad/s}$: $1/(j \cdot 1/4) = -j4\,\Omega$, $j2\,\Omega$ y $1/(j \cdot 1/8) = -j8\,\Omega$; la fuente es $12\angle 0^\circ\,\text{V}$ e $\mathbf{I}_o = (12 - \mathbf{V}_A)/4$.
Sin el resistor de 2 Ω, las LCK en $A$ y en $B$ son

$$
\frac{12 - \mathbf{V}_A}{4} = \frac{\mathbf{V}_A}{-j4} + \frac{\mathbf{V}_A - \mathbf{V}_B}{j2} + 3\,\frac{12 - \mathbf{V}_A}{4},
\qquad
\frac{\mathbf{V}_A - \mathbf{V}_B}{j2} + 3\,\frac{12 - \mathbf{V}_A}{4} = \frac{\mathbf{V}_B}{-j8}
$$

$$
\begin{bmatrix} -0.5 - j0.25 & j0.5 \\ 0.75 + j0.5 & -j0.375 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_A \\ \mathbf{V}_B \end{bmatrix}
=
\begin{bmatrix} -6 \\ 9 \end{bmatrix}
$$

Para $\mathbf{Z}_{Th}$ se anula la fuente de 12 V (la controlada queda, con $\mathbf{I}_o = -\mathbf{V}_A/4$) y se inyecta 1 A en $B$: la misma matriz con el vector $[0,\ 1]$.

*Solución.*
El primer sistema da $\mathbf{V}_A = 7.08197 - j5.90164\,\text{V}$ y $\mathbf{V}_{Th} = \mathbf{V}_B = -2.36066 + j1.96721\,\text{V}$; el segundo, $\mathbf{Z}_{Th} = \mathbf{V}_B = -0.52459 - j2.22951\,\Omega$.
Con el resistor de 2 Ω conectado:

$$
\mathbf{V}_o = \mathbf{V}_{Th}\,\frac{2}{2 + \mathbf{Z}_{Th}} = \frac{2(-2.36066 + j1.96721)}{1.47541 - j2.22951} = -2.20183 - j0.66055 = 2.29878\angle -163.301^\circ\,\text{V}
$$

$$
v_o(t) = 2.299\cos(t - 163.3^\circ)\,\text{V}
$$

*Verificación.*
Análisis nodal directo con el resistor de 2 Ω (se suma $0.5\,\text{S}$ a la segunda fila de la diagonal): da $\mathbf{V}_A = 9.24771 - j6.82569\,\text{V}$ y $\mathbf{V}_B = -2.20183 - j0.66055\,\text{V}$, el mismo $\mathbf{V}_o$.
La netlist de la caja simula el circuito completo.
