*Planteo.*
En la figura 9.80, el terminal $a$ está a la izquierda y el terminal $b$ abajo, unido a toda la línea inferior.
De $a$ salen la reactancia de $j6\,\Omega$ hacia $b$, la reactancia de $-j4\,\Omega$ por arriba hacia el nodo de la derecha, $d$, y el resistor de 2 Ω hacia un nodo $x$.
De $x$ bajan $j8\,\Omega$ a $b$ y sale $-j6\,\Omega$ hacia un nodo $y$; de $y$ bajan $j8\,\Omega$ a $b$ y sale el resistor de 4 Ω hacia $d$; de $d$ baja $j12\,\Omega$ a $b$.
Se pide la impedancia equivalente entre $a$ y $b$.

*Ecuaciones.*
La reactancia de $-j4\,\Omega$ cierra un lazo $a$–$x$–$y$–$d$ con derivaciones a $b$ en cada nodo, así que la red no se reduce en serie y paralelo.
Se inyecta 1 A en $a$, con $b$ como referencia; la tensión de $a$ en volts es la impedancia en ohms.
El análisis nodal en $a$, $x$, $y$ y $d$ es

$$
\begin{bmatrix}
\tfrac{1}{j6} + \tfrac{1}{-j4} + \tfrac{1}{2} & -\tfrac{1}{2} & 0 & -\tfrac{1}{-j4} \\
-\tfrac{1}{2} & \tfrac{1}{2} + \tfrac{1}{j8} + \tfrac{1}{-j6} & -\tfrac{1}{-j6} & 0 \\
0 & -\tfrac{1}{-j6} & \tfrac{1}{-j6} + \tfrac{1}{j8} + \tfrac{1}{4} & -\tfrac{1}{4} \\
-\tfrac{1}{-j4} & 0 & -\tfrac{1}{4} & \tfrac{1}{-j4} + \tfrac{1}{4} + \tfrac{1}{j12}
\end{bmatrix}
\begin{bmatrix} \mathbf{V}_a \\ \mathbf{V}_x \\ \mathbf{V}_y \\ \mathbf{V}_d \end{bmatrix}
=
\begin{bmatrix} 1 \\ 0 \\ 0 \\ 0 \end{bmatrix}
$$

es decir, con los números,

$$
\begin{bmatrix}
0.5 + j0.0833333 & -0.5 & 0 & -j0.25 \\
-0.5 & 0.5 + j0.0416667 & -j0.166667 & 0 \\
0 & -j0.166667 & 0.25 + j0.0416667 & -0.25 \\
-j0.25 & 0 & -0.25 & 0.25 + j0.166667
\end{bmatrix}
\begin{bmatrix} \mathbf{V}_a \\ \mathbf{V}_x \\ \mathbf{V}_y \\ \mathbf{V}_d \end{bmatrix}
=
\begin{bmatrix} 1 \\ 0 \\ 0 \\ 0 \end{bmatrix}
$$

*Solución.*

$$
\mathbf{V}_a = 0.379449 + j1.45982\,\text{V},
\qquad
\mathbf{V}_x = -0.402428 + j1.40749\,\text{V},
\qquad
\mathbf{V}_y = -0.257600 + j2.69750\,\text{V},
\qquad
\mathbf{V}_d = 0.231145 + j2.92286\,\text{V}
$$

$$
\mathbf{Z}_{\text{eq}} = \frac{\mathbf{V}_a}{1\,\text{A}} = 0.379449 + j1.45982 = 1.50833\angle 75.4297^\circ\,\Omega
$$

*Verificación.*
Balance de potencia media con la fuente de prueba: la entrada absorbe $\tfrac{1}{2}\operatorname{Re}\,\mathbf{Z}_{\text{eq}} \cdot 1^2 = 0.189724\,\text{W}$.
Sólo los dos resistores absorben potencia media: por el de 2 Ω circulan $(\mathbf{V}_a - \mathbf{V}_x)/2 = 0.391813\angle 3.8291^\circ\,\text{A}$ y por el de 4 Ω $(\mathbf{V}_y - \mathbf{V}_d)/4 = 0.134549\angle -155.246^\circ\,\text{A}$, y $\tfrac{1}{2}(2 \cdot 0.391813^2 + 4 \cdot 0.134549^2) = 0.189724\,\text{W}$, lo mismo.
La netlist de la caja simula la red a 1 rad/s con la misma fuente de prueba y da la misma impedancia.
