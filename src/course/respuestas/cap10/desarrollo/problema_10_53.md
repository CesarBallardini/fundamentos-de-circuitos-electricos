*Planteo.*
En la figura 10.97, la fuente de $20\angle 0^\circ\,\text{V}$ ($+$ arriba) llega al nodo $A$ por el resistor de 4 Ω; de $A$ baja la reactancia de $j2\,\Omega$.
De $A$ sale la reactancia de $-j3\,\Omega$ hasta el nodo $B$, del que baja el resistor de 2 Ω; de $B$ sale la reactancia de $j4\,\Omega$ hasta el nodo $C$, del que baja la reactancia de $-j2\,\Omega$ con la tensión $\mathbf{V}_o$ ($+$ arriba).
Se pide $\mathbf{V}_o$ con transformaciones de fuente.

*Ecuaciones.*
1. La fuente con los 4 Ω pasa a $20/4 = 5\,\text{A}$ en paralelo con 4 Ω y con $j2\,\Omega$: $\mathbf{Z}_{p1} = 4 \parallel j2 = 0.8 + j1.6\,\Omega$.
2. Vuelve a una fuente de tensión $5\,\mathbf{Z}_{p1} = 4 + j8\,\text{V}$ en serie con $\mathbf{Z}_{p1}$ y con $-j3\,\Omega$: $\mathbf{Z}_1 = 0.8 - j1.4\,\Omega$.
3. Pasa a una fuente de corriente $(4 + j8)/\mathbf{Z}_1$ en paralelo con $\mathbf{Z}_1$ y con los 2 Ω: $\mathbf{Z}_{p2} = \mathbf{Z}_1 \parallel 2$.
4. Vuelve a una fuente de tensión $\mathbf{V}_2$ en serie con $\mathbf{Z}_{p2}$, y un divisor de tensión con $j4$ y $-j2\,\Omega$ da

$$
\mathbf{V}_o = \mathbf{V}_2\,\frac{-j2}{\mathbf{Z}_{p2} + j4 - j2}
$$

*Solución.*
$(4 + j8)/(0.8 - j1.4) = -3.07692 + j4.61538\,\text{A}$, $\mathbf{Z}_{p2} = 0.857143 - j0.571429\,\Omega$ y $\mathbf{V}_2 = (-3.07692 + j4.61538)(0.857143 - j0.571429) = j5.71429\,\text{V}$.
Con $\mathbf{Z}_{p2} + j2 = 0.857143 + j1.42857\,\Omega$:

$$
\mathbf{V}_o = \frac{j5.71429 \cdot (-j2)}{0.857143 + j1.42857} = 3.52941 - j5.88235 = 6.85994\angle -59.0362^\circ\,\text{V}
$$

*Verificación.*
Análisis nodal en $A$, $B$ y $C$ del circuito original:

$$
\begin{bmatrix} 0.25 - j0.166667 & -j0.333333 & 0 \\ -j0.333333 & 0.5 + j0.0833333 & j0.25 \\ 0 & j0.25 & j0.25 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_A \\ \mathbf{V}_B \\ \mathbf{V}_C \end{bmatrix}
=
\begin{bmatrix} 5 \\ 0 \\ 0 \end{bmatrix}
$$

da $\mathbf{V}_A = 10.5882 + j2.35294\,\text{V}$, $\mathbf{V}_B = -3.52941 + j5.88235\,\text{V}$ y $\mathbf{V}_C = 3.52941 - j5.88235\,\text{V} = \mathbf{V}_o$.
La netlist de la caja simula el circuito y da el mismo fasor.
