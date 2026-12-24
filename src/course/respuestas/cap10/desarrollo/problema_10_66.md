*Planteo.*
En la figura 10.109, la fuente de $2\sin\omega t\,\text{A}$ (flecha hacia arriba) y el resistor de 10 Ω, con $v_o$ ($+$ arriba), bajan del nodo $A$ a la referencia $b$.
De $A$ sale el capacitor de 10 mF hasta el nodo $X$, y de $X$ la fuente de $12\cos\omega t\,\text{V}$ ($+$ del lado de $a$) hasta el terminal $a$; de $a$ bajan el inductor de 1/2 H y la fuente controlada $2v_o$, con la flecha hacia $a$.
Se piden los equivalentes de Thevenin y de Norton en $a$-$b$ con $\omega = 10\,\text{rad/s}$.

*Ecuaciones.*
A 10 rad/s: $1/(j10 \cdot 0.01) = -j10\,\Omega$ y $j10 \cdot 0.5 = j5\,\Omega$; las fuentes son $2\sin 10t \to 2\angle -90^\circ = -j2\,\text{A}$ y $12\angle 0^\circ\,\text{V}$, con $\mathbf{V}_a = \mathbf{V}_X + 12$ y $\mathbf{V}_o = \mathbf{V}_A$.
LCK en $A$ y en el supernodo $X$-$a$ (con una corriente de prueba $\mathbf{I}_t$ que entra por $a$, nula para la tensión de circuito abierto):

$$
-j2 = \frac{\mathbf{V}_A}{10} + \frac{\mathbf{V}_A - \mathbf{V}_X}{-j10},
\qquad
\frac{\mathbf{V}_A - \mathbf{V}_X}{-j10} + 2\mathbf{V}_A + \mathbf{I}_t = \frac{\mathbf{V}_X + 12}{j5}
$$

$$
\begin{bmatrix} 0.1 + j0.1 & -j0.1 \\ -2 - j0.1 & -j0.1 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_A \\ \mathbf{V}_X \end{bmatrix}
=
\begin{bmatrix} -j2 \\ j2.4 + \mathbf{I}_t \end{bmatrix}
$$

*Solución.*
Con $\mathbf{I}_t = 0$: $\mathbf{V}_A = -0.197753 - j2.0764\,\text{V}$, $\mathbf{V}_X = 17.7258 - j1.87865\,\text{V}$ y

$$
\mathbf{V}_{Th} = \mathbf{V}_X + 12 = 29.7258 - j1.87865 = 29.7851\angle -3.61624^\circ\,\text{V}
$$

Con las fuentes independientes anuladas ($-j2 \to 0$, $12 \to 0$, que borra el $j2.4$) e $\mathbf{I}_t = 1\,\text{A}$, el sistema da $\mathbf{V}_X = \mathbf{V}_a$:

$$
\mathbf{Z}_{Th} = \mathbf{Z}_N = -0.426966 + j0.516854 = 0.670402\angle 129.56^\circ\,\Omega
$$

$$
\mathbf{I}_N = \frac{\mathbf{V}_{Th}}{\mathbf{Z}_{Th}} = -30.4 - j32.4 = 44.4288\angle -133.176^\circ\,\text{A}
$$

La parte real negativa de $\mathbf{Z}_{Th}$ se debe a la fuente controlada.

*Verificación.*
Corriente de cortocircuito directa: con $a$ unido a $b$, $\mathbf{V}_X = -12\,\text{V}$ y el inductor queda en corto; la LCK en $A$, $-j2 = \mathbf{V}_A/10 + (\mathbf{V}_A + 12)/(-j10)$, da $\mathbf{V}_A = -16 - j16\,\text{V}$.
Por el corto pasan la corriente que llega por la fuente de tensión y la de la controlada: $(\mathbf{V}_A + 12)/(-j10) + 2\mathbf{V}_A = -30.4 - j32.4\,\text{A}$, igual a $\mathbf{I}_N$.
La netlist de la caja simula el circuito.
