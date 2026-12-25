*Planteo.*
En la figura 11.46, la fuente de $12\angle 0^\circ\,\text{V}$ ($+$ arriba) llega por el resistor de 1 Ω al nodo $b$, del que baja la reactancia de $j1\,\Omega$ con $\mathbf{V}_o$ ($+$ arriba).
De $b$, la reactancia de $-j1\,\Omega$ lleva al nodo $c$, del que bajan la fuente de corriente controlada $2\mathbf{V}_o$ (flecha hacia arriba, inyecta en $c$) y la carga $\mathbf{Z}_L$.
Se piden la carga de máxima transferencia y la potencia máxima; los fasores son de pico.

*Tensión de Thevenin.*
Sin la carga, la LCK en $c$ dice que la corriente que sale de $c$ por $-j1\,\Omega$ es la de la fuente controlada:

$$
\frac{\mathbf{V}_c - \mathbf{V}_o}{-j1} = 2\mathbf{V}_o
\quad\Rightarrow\quad
\mathbf{V}_c = \mathbf{V}_o(1 - j2)
$$

La LCK en $b$, con esa misma corriente entrando a $b$, es $(12 - \mathbf{V}_o)/1 + 2\mathbf{V}_o = \mathbf{V}_o/(j1)$, es decir $12 = \mathbf{V}_o(-1 - j1)$:

$$
\mathbf{V}_o = -6 + j6\,\text{V},
\qquad
\mathbf{V}_{Th} = \mathbf{V}_c = 6 + j18 = 18.9737\angle 71.5651^\circ\,\text{V}
$$

*Impedancia de Thevenin.*
Con la fuente de 12 V en cortocircuito (la controlada queda) y 1 A inyectado en $c$:

$$
\begin{bmatrix} 1 & -j1 \\ -2 - j1 & j1 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_o \\ \mathbf{V}_c \end{bmatrix}
=
\begin{bmatrix} 0 \\ 1 \end{bmatrix}
$$

La primera fila es la LCK en $b$ ($1 - j1 + j1 = 1$ en la diagonal) y la segunda la de $c$, con la fuente controlada; da $\mathbf{Z}_{Th} = \mathbf{V}_c = 0.5 + j0.5\,\Omega$.

*Solución.*

$$
\mathbf{Z}_L = \mathbf{Z}_{Th}^* = 0.5 - j0.5\,\Omega
$$

$$
P_{máx} = \frac{|\mathbf{V}_{Th}|^2}{8R_{Th}} = \frac{18.9737^2}{8 \cdot 0.5} = \frac{360}{4} = 90\,\text{W}
$$

*Verificación.*
Corriente de cortocircuito: con $c$ unido a la referencia, la LCK en $b$ da $12 - \mathbf{V}_o = \mathbf{V}_o/(j1) + \mathbf{V}_o/(-j1)$, así que $\mathbf{V}_o = 12\,\text{V}$, y por el corto circulan $12/(-j1) + 2 \cdot 12 = 24 + j12\,\text{A}$; el cociente $\mathbf{V}_{Th}/\mathbf{I}_{cc} = (6 + j18)/(24 + j12) = 0.5 + j0.5\,\Omega$ confirma $\mathbf{Z}_{Th}$.
Con $\mathbf{Z}_L$ conectada, el análisis nodal da $\mathbf{V}_c = 12 + j6\,\text{V}$, y la carga absorbe $\tfrac{1}{2}|\mathbf{V}_c|^2\operatorname{Re}(1/\mathbf{Z}_L) = \tfrac{1}{2} \cdot 180 \cdot 1 = 90\,\text{W}$.
La netlist de la caja calcula $\mathbf{V}_{Th}$ y $\mathbf{Z}_{Th}$ con dos copias del circuito.
