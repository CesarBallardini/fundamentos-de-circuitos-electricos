*Planteo.*
En la figura 10.63, entre los nodos 1 y 2 están, en paralelo, la reactancia de $j4\,\Omega$ y la fuente de $20\angle 30^\circ\,\text{A}$, cuya flecha va de 1 hacia 2.
Del nodo 1 bajan a tierra la reactancia de $-j2\,\Omega$ y el resistor de 10 Ω; del nodo 2, las reactancias de $j2\,\Omega$ y $-j5\,\Omega$.
Se piden las tensiones de los nodos 1 y 2 con el análisis nodal.

*Ecuaciones.*
La fuente saca $20\angle 30^\circ = 17.3205 + j10\,\text{A}$ del nodo 1 y la inyecta en el 2.
Con las admitancias $1/(-j2) = j0.5$, $1/10 = 0.1$, $1/(j4) = -j0.25$, $1/(j2) = -j0.5$ y $1/(-j5) = j0.2\,\text{S}$:

$$
\begin{bmatrix} 0.1 + j0.25 & j0.25 \\ j0.25 & -j0.55 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_1 \\ \mathbf{V}_2 \end{bmatrix}
=
\begin{bmatrix} -20\angle 30^\circ \\ 20\angle 30^\circ \end{bmatrix}
$$

La diagonal tiene la suma de las admitancias de cada nodo ($j0.5 + 0.1 - j0.25$ y $-j0.25 - j0.5 + j0.2$), y fuera de ella va menos la admitancia compartida, $-(-j0.25)$.

*Solución.*
El determinante es $(0.1 + j0.25)(-j0.55) - (j0.25)^2 = 0.2 - j0.055$, y con la regla de Cramer:

$$
\mathbf{V}_1 = -20.5878 + j20.3191 = 28.9262\angle 135.376^\circ\,\text{V}
$$

$$
\mathbf{V}_2 = -27.5399 + j40.7278 = 49.165\angle 124.066^\circ\,\text{V}
$$

*Verificación.*
Balance de potencia compleja: la fuente lleva su corriente de 1 a 2 y entrega $\tfrac{1}{2}(\mathbf{V}_2 - \mathbf{V}_1)(20\angle 30^\circ)^* = 41.8361 + j211.505\,\text{VA}$.
El único resistor disipa $\tfrac{1}{2} \cdot 28.9262^2/10 = 41.8361\,\text{W}$, y las cuatro reactancias absorben en total $j211.505\,\text{var}$.
La netlist de la caja simula el circuito y da los mismos fasores.
