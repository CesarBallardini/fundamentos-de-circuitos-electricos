*Planteo.*
En la figura 10.60, la fuente de $4\angle 0^\circ\,\text{V}$ ($+$ arriba) fija el nodo $A$ de la izquierda.
Por arriba, la reactancia de $-j5\,\Omega$ lleva $\mathbf{I}_o$ de $A$ hacia el nodo $C$ de la derecha; por el medio, dos resistores de 2 Ω unen $A$ con el nodo central $B$ y $B$ con $C$.
La fuente de corriente controlada $2\mathbf{I}_o$ sube desde la línea inferior hacia $B$, y de $C$ baja la reactancia de $j8\,\Omega$.
Se pide $\mathbf{I}_o$ con el análisis nodal.

*Ecuaciones.*
Con la línea inferior como referencia, $\mathbf{V}_A = 4\,\text{V}$ y $\mathbf{I}_o = (4 - \mathbf{V}_C)/(-j5) = j0.2\,(4 - \mathbf{V}_C)$.
LCK en $B$ y en $C$:

$$
\frac{4 - \mathbf{V}_B}{2} + 2\mathbf{I}_o = \frac{\mathbf{V}_B - \mathbf{V}_C}{2},
\qquad
\mathbf{I}_o + \frac{\mathbf{V}_B - \mathbf{V}_C}{2} = \frac{\mathbf{V}_C}{j8}
$$

Al sustituir $\mathbf{I}_o$ y ordenar:

$$
\begin{bmatrix} -1 & 0.5 - j0.4 \\ 0.5 & -0.5 - j0.075 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_B \\ \mathbf{V}_C \end{bmatrix}
=
\begin{bmatrix} -2 - j1.6 \\ -j0.8 \end{bmatrix}
$$

*Solución.*

$$
\mathbf{V}_B = 4.85973 + j0.0542986\,\text{V},
\qquad
\mathbf{V}_C = 4.99548 + j0.904977\,\text{V}
$$

$$
\mathbf{I}_o = j0.2\,(4 - \mathbf{V}_C) = 0.180995 - j0.199095 = 0.269069\angle -47.7263^\circ\,\text{A} = 269.1\angle -47.73^\circ\,\text{mA}
$$

*Verificación.*
LCK con los valores: por los resistores circulan $(4 - \mathbf{V}_B)/2 = -0.429864 - j0.0271493\,\text{A}$ y $(\mathbf{V}_B - \mathbf{V}_C)/2 = -0.0678733 - j0.425339\,\text{A}$; en $B$, $-0.429864 - j0.0271493 + 2\mathbf{I}_o$ da el segundo, y en $C$, $\mathbf{I}_o$ más el segundo da $\mathbf{V}_C/(j8) = 0.113122 - j0.624434\,\text{A}$.
Balance de potencia compleja: por el $+$ de la fuente de tensión sale $\mathbf{I}_o + (4 - \mathbf{V}_B)/2 = -0.248869 - j0.226244\,\text{A}$, así que entrega $\tfrac{1}{2} \cdot 4\,(-0.248869 - j0.226244)^* = -0.497738 + j0.452489\,\text{VA}$; la fuente controlada entrega $\tfrac{1}{2}\mathbf{V}_B(2\mathbf{I}_o)^* = 0.868778 + j0.977376\,\text{VA}$.
En total, $0.371041 + j1.42986\,\text{VA}$: los resistores disipan $0.371041\,\text{W}$, el inductor absorbe $j1.61086$ y el capacitor $-j0.180995\,\text{var}$.
La respuesta impresa en el apéndice G, $199.5\angle 86.89^\circ\,\text{mA}$, no cumple estas ecuaciones; ninguna variante de signos o de valores de la figura da lo impreso.
La netlist de la caja simula el circuito y da el mismo fasor.
