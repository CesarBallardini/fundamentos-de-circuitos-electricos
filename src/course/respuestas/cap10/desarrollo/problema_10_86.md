*Planteo.*
En la figura 10.128, la fuente de $60\angle 30^\circ\,\text{V}$ ($+$ arriba) fija el nodo $\mathbf{V}_1$.
De $\mathbf{V}_1$ a $\mathbf{V}_2$ y de $\mathbf{V}_2$ a $\mathbf{V}_3$ van reactancias de $j10\,\Omega$; de $\mathbf{V}_2$ y de $\mathbf{V}_3$ bajan reactancias de $-j4\,\Omega$; el resistor de 8 Ω une $\mathbf{V}_1$ con $\mathbf{V}_3$, y la fuente de $4\angle 0^\circ\,\text{A}$ (flecha hacia arriba) inyecta su corriente en $\mathbf{V}_3$.
Se piden $\mathbf{V}_1$, $\mathbf{V}_2$ y $\mathbf{V}_3$ con el simulador.

*Ecuaciones.*
En la netlist, con $\omega = 1\,\text{rad/s}$, cada $j10\,\Omega$ es un inductor de 10 H y cada $-j4\,\Omega$ un capacitor de 0.25 F.
$\mathbf{V}_1 = 60\angle 30^\circ = 51.9615 + j30\,\text{V}$ lo da la fuente; las LCK en $\mathbf{V}_2$ y $\mathbf{V}_3$ son

$$
\frac{\mathbf{V}_2 - \mathbf{V}_1}{j10} + \frac{\mathbf{V}_2}{-j4} + \frac{\mathbf{V}_2 - \mathbf{V}_3}{j10} = 0,
\qquad
\frac{\mathbf{V}_3 - \mathbf{V}_2}{j10} + \frac{\mathbf{V}_3}{-j4} + \frac{\mathbf{V}_3 - \mathbf{V}_1}{8} = 4
$$

$$
\begin{bmatrix} j0.05 & j0.1 \\ j0.1 & 0.125 + j0.15 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_2 \\ \mathbf{V}_3 \end{bmatrix}
=
\begin{bmatrix} 3 - j5.19615 \\ 10.4952 + j3.75 \end{bmatrix}
$$

La diagonal de $\mathbf{V}_2$ es pequeña, $-j0.1 - j0.1 + j0.25 = j0.05\,\text{S}$, porque las dos inductancias y el capacitor casi resuenan.

*Solución.*

$$
\mathbf{V}_1 = 60\angle 30^\circ\,\text{V},
\qquad
\mathbf{V}_2 = -87.8992 - j279.867 = 293.346\angle -107.436^\circ\,\text{V},
\qquad
\mathbf{V}_3 = -8.01194 + j109.934 = 110.225\angle 94.1683^\circ\,\text{V}
$$

*Verificación.*
Balance de potencia compleja: la fuente de tensión entrega $\tfrac{1}{2}\mathbf{V}_1\mathbf{I}_1^*$, con $\mathbf{I}_1 = (\mathbf{V}_1 - \mathbf{V}_2)/(j10) + (\mathbf{V}_1 - \mathbf{V}_3)/8$, y la de corriente $\tfrac{1}{2}\mathbf{V}_3 \cdot 4$; entre las dos, $624.138 + j1420.08\,\text{VA}$.
El resistor disipa $\tfrac{1}{2}|\mathbf{V}_1 - \mathbf{V}_3|^2/8 = 624.138\,\text{W}$ y las cuatro reactancias absorben $1420.08\,\text{var}$.
La netlist de la caja da los mismos fasores.
