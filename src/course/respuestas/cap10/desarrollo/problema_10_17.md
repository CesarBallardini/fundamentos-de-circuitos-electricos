*Planteo.*
En la figura 10.66, la fuente de $100\angle 20^\circ\,\text{V}$ ($+$ arriba) fija el cable superior, nodo $A$.
De $A$ bajan la reactancia de $j4\,\Omega$ hasta el nodo $B$ y el resistor de 1 Ω hasta el nodo $C$; de $B$ baja el resistor de 3 Ω y de $C$ la reactancia de $-j2\,\Omega$ hasta la línea inferior, y entre $B$ y $C$ el resistor de 2 Ω lleva $\mathbf{I}_o$ de $B$ hacia $C$.
Se pide $\mathbf{I}_o$ con el análisis nodal.

*Ecuaciones.*
Es un puente con el resistor de 2 Ω en la diagonal.
Con $\mathbf{V}_A = 100\angle 20^\circ = 93.9693 + j34.202\,\text{V}$, las LCK en $B$ y en $C$ son

$$
\frac{\mathbf{V}_A - \mathbf{V}_B}{j4} = \frac{\mathbf{V}_B}{3} + \frac{\mathbf{V}_B - \mathbf{V}_C}{2},
\qquad
\frac{\mathbf{V}_A - \mathbf{V}_C}{1} + \frac{\mathbf{V}_B - \mathbf{V}_C}{2} = \frac{\mathbf{V}_C}{-j2}
$$

$$
\begin{bmatrix} 0.833333 - j0.25 & -0.5 \\ -0.5 & 1.5 + j0.5 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_B \\ \mathbf{V}_C \end{bmatrix}
=
\begin{bmatrix} 8.5505 - j23.4923 \\ 93.9693 + j34.202 \end{bmatrix}
$$

*Solución.*

$$
\mathbf{V}_B = 63.0629 - j14.6576\,\text{V},
\qquad
\mathbf{V}_C = 80.6751 - j8.97623\,\text{V}
$$

$$
\mathbf{I}_o = \frac{\mathbf{V}_B - \mathbf{V}_C}{2} = -8.80607 - j2.8407 = 9.25292\angle -162.121^\circ\,\text{A}
$$

El signo negativo indica que la corriente circula de $C$ hacia $B$.

*Verificación.*
Thevenin entre $B$ y $C$, con el resistor de 2 Ω retirado: los dos divisores dan $\mathbf{V}_B = 100\angle 20^\circ \cdot 3/(3 + j4) = 50.2459 - j32.7925\,\text{V}$ y $\mathbf{V}_C = 100\angle 20^\circ \cdot (-j2)/(1 - j2) = 88.8562 - j10.2261\,\text{V}$, así que $\mathbf{V}_{Th} = -38.6103 - j22.5664\,\text{V}$.
Con la fuente en corto, $\mathbf{Z}_{Th} = (j4 \parallel 3) + (1 \parallel -j2) = 2.72 + j1.04\,\Omega$, y $\mathbf{I}_o = \mathbf{V}_{Th}/(\mathbf{Z}_{Th} + 2) = -8.80607 - j2.8407\,\text{A}$.
La netlist de la caja simula el circuito y da el mismo fasor.
