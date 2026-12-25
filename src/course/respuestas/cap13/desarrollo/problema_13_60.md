*Planteo.*
En la figura 13.125, la fuente $120\angle 0^\circ\,\text{V}$ ($+$ arriba) envía $\mathbf{I}_1$ por el resistor de 4 Ω al primario de un transformador ideal 1:4.
$\mathbf{I}_2$ sale del secundario hacia un resistor de 10 Ω en paralelo con la rama formada por un resistor de 5 Ω y el primario de un ideal 1:2, de cuyo secundario sale $\mathbf{I}_3$ hacia la carga de 40 Ω; todos los puntos están arriba.
Se piden a) $\mathbf{I}_1$, $\mathbf{I}_2$ e $\mathbf{I}_3$ y b) la potencia del resistor de 40 Ω.

*Ecuaciones.*
Con los puntos arriba y las corrientes saliendo por el punto de cada secundario, cada corriente de secundario es la de su primario dividida por $n$: $\mathbf{I}_2 = \mathbf{I}_1/4$, e $\mathbf{I}_3$ es la corriente del primario del segundo transformador dividida por 2.
Se refleja de derecha a izquierda: $40/2^2 = 10\,\Omega$, que con los 5 Ω forma una rama de 15 Ω; en paralelo con los 10 Ω, y luego dividida por $4^2$:

$$
\mathbf{Z}_{ent} = 4 + \frac{1}{16}\,\frac{10 \cdot 15}{10 + 15},
\qquad
\mathbf{I}_1 = \frac{120}{\mathbf{Z}_{ent}}
$$

*Solución.*
$10 \parallel 15 = 6\,\Omega$; reflejado, $0.375\,\Omega$; $\mathbf{Z}_{ent} = 4.375\,\Omega$.

a)

$$
\mathbf{I}_1 = \frac{120}{4.375} = 27.4286\,\text{A},
\qquad
\mathbf{I}_2 = \frac{27.4286}{4} = 6.85714\,\text{A}
$$

La rama de 15 Ω toma $6.85714 \cdot 10/25 = 2.74286\,\text{A}$, y

$$
\mathbf{I}_3 = \frac{2.74286}{2} = 1.37143\,\text{A}
$$

Las tres corrientes están en fase con la fuente (todo es resistivo).

b)

$$
P_{40} = 1.37143^2 \cdot 40 = 75.2327\,\text{W}
$$

con el fasor de la fuente eficaz (la figura no lo rotula).

*Verificación.*
Tensiones: el secundario del primero tiene $10 \cdot (6.85714 - 2.74286) = 41.1429\,\text{V}$, que es $4\mathbf{V}_1 = 4 \cdot 0.375 \cdot 27.4286$; el primario del segundo, $41.1429 - 5 \cdot 2.74286 = 27.4286\,\text{V}$, la mitad de los $40 \cdot 1.37143 = 54.8571\,\text{V}$ de la carga.
Balance: la fuente entrega $120 \cdot 27.4286 = 3291.43\,\text{W}$, y $4 \cdot 27.4286^2 + 10 \cdot 4.11429^2 + 5 \cdot 2.74286^2 + 75.2327 = 3009.31 + 169.273 + 37.6163 + 75.2327 = 3291.43\,\text{W}$.
La netlist de la caja simula el circuito y da las mismas corrientes.
