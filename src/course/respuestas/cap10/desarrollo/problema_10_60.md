*Planteo.*
En la figura 10.103, la fuente de $20\angle 0^\circ\,\text{V}$ ($+$ arriba) llega por el resistor de 10 Ω al nodo $c$, del que baja la reactancia de $j5\,\Omega$; de $c$ sale la reactancia de $-j4\,\Omega$ hasta el cable superior, en el que están los terminales $d$ y $a$ (un solo nodo).
A ese nodo entra la fuente de $4\angle 0^\circ\,\text{A}$ (flecha hacia arriba), y de él baja el resistor de 4 Ω hasta $b$, la referencia.
Se piden los equivalentes de Thevenin vistos desde $a$-$b$ y desde $c$-$d$.

*Ecuaciones.*
Las tensiones a circuito abierto salen del análisis nodal en $c$ y en $a$:

$$
\frac{20 - \mathbf{V}_c}{10} = \frac{\mathbf{V}_c}{j5} + \frac{\mathbf{V}_c - \mathbf{V}_a}{-j4},
\qquad
\frac{\mathbf{V}_c - \mathbf{V}_a}{-j4} + 4 = \frac{\mathbf{V}_a}{4}
$$

$$
\begin{bmatrix} 0.1 + j0.05 & -j0.25 \\ -j0.25 & 0.25 + j0.25 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_c \\ \mathbf{V}_a \end{bmatrix}
=
\begin{bmatrix} 2 \\ 4 \end{bmatrix}
$$

Con las fuentes anuladas, $10 \parallel j5 = 2 + j4\,\Omega$ y las impedancias son

$$
\mathbf{Z}_{ab} = 4 \parallel (-j4 + 2 + j4) = 4 \parallel 2,
\qquad
\mathbf{Z}_{cd} = -j4 \parallel (2 + j4 + 4)
$$

*Solución.*
El sistema da $\mathbf{V}_c = 13.3333 + j13.3333\,\text{V}$ y $\mathbf{V}_a = 8 + j5.33333\,\text{V}$.
a) $\mathbf{V}_{Th} = \mathbf{V}_a = 8 + j5.33333 = 9.6148\angle 33.6901^\circ\,\text{V}$ y $\mathbf{Z}_{Th} = 4 \parallel 2 = 1.33333\,\Omega$.
b) $\mathbf{V}_{Th} = \mathbf{V}_c - \mathbf{V}_d = \mathbf{V}_c - \mathbf{V}_a = 5.33333 + j8 = 9.6148\angle 56.3099^\circ\,\text{V}$ y

$$
\mathbf{Z}_{Th} = \frac{-j4\,(6 + j4)}{6} = 2.66667 - j4 = 4.8074\angle -56.3099^\circ\,\Omega
$$

*Verificación.*
Superposición para $\mathbf{V}_a$: sólo la fuente de 20 V da, por el equivalente de Thevenin de la izquierda ($20 \cdot j5/(10 + j5) = 4 + j8\,\text{V}$ con $2 + j4\,\Omega$), $\mathbf{V}_a' = (4 + j8) \cdot 4/(2 + j4 - j4 + 4) = 2.66667 + j5.33333\,\text{V}$; sólo la fuente de 4 A da $\mathbf{V}_a'' = 4 \cdot 1.33333 = 5.33333\,\text{V}$; la suma es $8 + j5.33333\,\text{V}$.
La netlist de la caja simula los dos circuitos abiertos y las dos fuentes de prueba.
