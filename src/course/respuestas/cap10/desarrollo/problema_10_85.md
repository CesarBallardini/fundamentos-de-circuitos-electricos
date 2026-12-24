*Planteo.*
En la figura 10.127, el nodo superior $T$ tiene el resistor de 2 Ω hasta el nodo $A$ y el de 1 Ω hasta el nodo $C$, con $\mathbf{V}_o$ ($+$ en $T$); la fuente controlada $0.25\mathbf{V}_x$ lleva corriente de $T$ hacia el nodo central $B$.
La fuente de $2\angle 0^\circ\,\text{A}$ (flecha hacia arriba) inyecta su corriente en $A$, y de $A$ sale el resistor de 1 Ω hasta $B$, con $\mathbf{V}_x$ ($+$ en $A$).
De $B$ baja la reactancia de $j1\,\Omega$ y sale la de $-j1\,\Omega$ hasta $C$, del que baja el resistor de 2 Ω.
Se pide $\mathbf{V}_o$ con el simulador.

*Ecuaciones.*
En la netlist, con $\omega = 1\,\text{rad/s}$, $j1\,\Omega$ es un inductor de 1 H, $-j1\,\Omega$ un capacitor de 1 F y la fuente controlada un elemento G de 0.25 S controlado por $\mathbf{V}_A - \mathbf{V}_B$.
Las LCK en $T$, $A$, $B$ y $C$, con $\mathbf{V}_x = \mathbf{V}_A - \mathbf{V}_B$:

$$
\begin{bmatrix} 1.5 & -0.25 & -0.25 & -1 \\ -0.5 & 1.5 & -1 & 0 \\ 0 & -1.25 & 1.25 & -j1 \\ -1 & 0 & -j1 & 1.5 + j1 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_T \\ \mathbf{V}_A \\ \mathbf{V}_B \\ \mathbf{V}_C \end{bmatrix}
=
\begin{bmatrix} 0 \\ 2 \\ 0 \\ 0 \end{bmatrix}
$$

En la fila de $T$, la corriente $0.25(\mathbf{V}_A - \mathbf{V}_B)$ que sale hacia $B$ suma $-0.5 + 0.25 = -0.25$ al coeficiente de $\mathbf{V}_A$; en la de $B$, la que llega suma $-1 - 0.25$; las admitancias $1/(j1)$ y $1/(-j1)$ se cancelan en la diagonal de $B$.

*Solución.*
El sistema da $\mathbf{V}_T = 0.544109 + j1.67798\,\text{V}$, $\mathbf{V}_A = 2.03701 + j1.85564\,\text{V}$, $\mathbf{V}_B = 0.783467 + j1.94448\,\text{V}$ y $\mathbf{V}_C = 0.111043 + j1.56693\,\text{V}$.

$$
\mathbf{V}_o = \mathbf{V}_T - \mathbf{V}_C = 0.433066 + j0.111043 = 0.447076\angle 14.3814^\circ\,\text{V}
$$

*Verificación.*
Balance de potencia compleja: la fuente de 2 A entrega $\tfrac{1}{2}\mathbf{V}_A \cdot 2 = 2.03701 + j1.85564\,\text{VA}$ y la controlada, $-\tfrac{1}{2}(\mathbf{V}_T - \mathbf{V}_B)(0.25\mathbf{V}_x)^* = 0.0345466 + j0.044417\,\text{VA}$; en total, $2.07156 + j1.90006\,\text{VA}$.
Los cuatro resistores disipan 2.07156 W y las dos reactancias absorben $\tfrac{1}{2}(|\mathbf{V}_B|^2 - |\mathbf{V}_B - \mathbf{V}_C|^2) = 1.90006\,\text{var}$.
La netlist de la caja da el mismo fasor.
