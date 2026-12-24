*Planteo.*
En la figura 10.126, el nodo superior $T$ tiene la reactancia de $-j2\,\Omega$ hasta el nodo $A$ y el resistor de 2 Ω a la referencia, con $\mathbf{V}_o$ ($+$ arriba).
La fuente de $3\angle 0^\circ\,\text{A}$ (flecha hacia arriba) inyecta su corriente en $A$; de $A$ sale la reactancia de $j4\,\Omega$ hasta el nodo $B$, del que baja el resistor de 1 Ω con $\mathbf{V}_x$ ($+$ arriba).
La fuente controlada $2\mathbf{V}_x$ lleva corriente de $T$ hacia $B$ (flecha hacia abajo).
Se pide $\mathbf{V}_o$ con el simulador.

*Ecuaciones.*
El circuito viene dado con impedancias; en la netlist, con $\omega = 1\,\text{rad/s}$, $-j2\,\Omega$ es un capacitor de 0.5 F y $j4\,\Omega$ un inductor de 4 H, y la fuente controlada es un elemento G de 2 S controlado por $\mathbf{V}_B$.
Las ecuaciones nodales que resuelve el simulador, con $\mathbf{V}_x = \mathbf{V}_B$:

$$
\frac{\mathbf{V}_T - \mathbf{V}_A}{-j2} + 2\mathbf{V}_B + \frac{\mathbf{V}_T}{2} = 0,
\qquad
3 = \frac{\mathbf{V}_A - \mathbf{V}_T}{-j2} + \frac{\mathbf{V}_A - \mathbf{V}_B}{j4},
\qquad
2\mathbf{V}_B + \frac{\mathbf{V}_A - \mathbf{V}_B}{j4} = \mathbf{V}_B
$$

$$
\begin{bmatrix} 0.5 + j0.5 & -j0.5 & 2 \\ -j0.5 & j0.25 & j0.25 \\ 0 & j0.25 & -1 - j0.25 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_T \\ \mathbf{V}_A \\ \mathbf{V}_B \end{bmatrix}
=
\begin{bmatrix} 0 \\ 3 \\ 0 \end{bmatrix}
$$

*Solución.*
$\mathbf{V}_A = 0.461538 - j9.69231\,\text{V}$, $\mathbf{V}_B = \mathbf{V}_x = 2.30769 - j0.461538\,\text{V}$ y

$$
\mathbf{V}_o = \mathbf{V}_T = 1.38462 + j0.923077 = 1.6641\angle 33.6901^\circ\,\text{V}
$$

*Verificación.*
Balance de potencia compleja: la fuente de 3 A entrega $\tfrac{1}{2}\mathbf{V}_A \cdot 3 = 0.692308 - j14.5385\,\text{VA}$ y la controlada, $-\tfrac{1}{2}(\mathbf{V}_T - \mathbf{V}_B)(2\mathbf{V}_B)^* = 2.76923 - j2.76923\,\text{VA}$; en total, $3.46154 - j17.3077\,\text{VA}$.
Los resistores disipan $\tfrac{1}{2}(|\mathbf{V}_T|^2/2 + |\mathbf{V}_B|^2/1) = 3.46154\,\text{W}$, y las reactancias absorben $\tfrac{1}{2}(|\mathbf{V}_A - \mathbf{V}_B|^2/4 - |\mathbf{V}_T - \mathbf{V}_A|^2/2) = -17.3077\,\text{var}$.
La netlist de la caja da el mismo fasor.
