*Planteo.*
En la figura 11.44, la fuente de $40\angle 0^\circ\,\text{V}$ ($+$ arriba) fija el nodo superior izquierdo $a$.
De $a$ salen la reactancia de $j2\,\Omega$ (arriba) hasta el nodo derecho $c$, y el resistor de 4 Ω hasta el nodo central $b$; entre $b$ y $c$ está la reactancia de $-j3\,\Omega$, y de $c$ baja el resistor de 5 Ω.
La carga $\mathbf{Z}_L$ va de $b$ a la referencia.
Se piden la carga de máxima transferencia y la potencia que recibe; los fasores son de pico.

*Tensión de Thevenin.*
Sin la carga, las LCK en $b$ y en $c$ son

$$
\frac{40 - \mathbf{V}_b}{4} + \frac{\mathbf{V}_c - \mathbf{V}_b}{-j3} = 0,
\qquad
\frac{40 - \mathbf{V}_c}{j2} + \frac{\mathbf{V}_b - \mathbf{V}_c}{-j3} = \frac{\mathbf{V}_c}{5}
$$

$$
\begin{bmatrix} 0.25 + j0.333333 & -j0.333333 \\ -j0.333333 & 0.2 - j0.166667 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_b \\ \mathbf{V}_c \end{bmatrix}
=
\begin{bmatrix} 10 \\ -j20 \end{bmatrix}
$$

que da $\mathbf{V}_c = 29.4891 - j11.0949\,\text{V}$ y $\mathbf{V}_{Th} = \mathbf{V}_b = 38.5985 - j12.146 = 40.4645\angle -17.4675^\circ\,\text{V}$.

*Impedancia de Thevenin.*
Con la fuente en cortocircuito, $a$ queda en la referencia: el resistor de 4 Ω va de $b$ a la referencia, y $c$ queda unido a ella por $j2 \parallel 5 = 0.689655 + j1.72414\,\Omega$.

$$
\mathbf{Z}_{Th} = 4 \parallel \left(-j3 + 0.689655 + j1.72414\right) = 4 \parallel (0.689655 - j1.27586) = 0.823358 - j0.864234\,\Omega
$$

*Solución.*

$$
\mathbf{Z}_L = \mathbf{Z}_{Th}^* = 0.823358 + j0.864234\,\Omega
$$

$$
P_{máx} = \frac{|\mathbf{V}_{Th}|^2}{8R_{Th}} = \frac{40.4645^2}{8 \cdot 0.823358} = 248.582\,\text{W}
$$

*Verificación.*
Análisis nodal directo con la carga $\mathbf{Z}_L$ conectada (se suma $1/\mathbf{Z}_L$ a la primera fila de la diagonal): da $\mathbf{V}_b = 25.6738 + j14.1844\,\text{V}$, y la carga absorbe $\tfrac{1}{2}|\mathbf{V}_b|^2\operatorname{Re}(1/\mathbf{Z}_L) = 248.582\,\text{W}$.
La netlist de la caja calcula $\mathbf{V}_{Th}$ y $\mathbf{Z}_{Th}$ con dos copias del circuito y da los mismos valores.
