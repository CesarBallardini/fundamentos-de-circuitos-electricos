*Planteo.*
En la figura 10.64, la fuente de $20\angle -90^\circ\,\text{V}$ ($+$ arriba) llega al nodo $A$ por el resistor de 2 Ω; de $A$ baja la reactancia de $-j2\,\Omega$, con $\mathbf{I}$ hacia abajo.
Entre $A$ y el nodo $B$ están la reactancia de $j1\,\Omega$ y, por arriba, la fuente de $5\angle 0^\circ\,\text{A}$ con la flecha de $A$ hacia $B$.
De $B$ bajan el resistor de 4 Ω y la fuente de corriente controlada $2\mathbf{I}$, cuya flecha sube hacia $B$.
Se pide $\mathbf{I}$ con el análisis nodal.

*Ecuaciones.*
Con $\mathbf{I} = \mathbf{V}_A/(-j2) = j0.5\,\mathbf{V}_A$, las LCK en $A$ y en $B$ son

$$
\frac{-j20 - \mathbf{V}_A}{2} = \frac{\mathbf{V}_A}{-j2} + \frac{\mathbf{V}_A - \mathbf{V}_B}{j1} + 5,
\qquad
\frac{\mathbf{V}_A - \mathbf{V}_B}{j1} + 5 + 2\mathbf{I} = \frac{\mathbf{V}_B}{4}
$$

Con $1/(j1) = -j1\,\text{S}$ y $2\mathbf{I} = j\mathbf{V}_A$, el término de la fuente controlada cancela el de $\mathbf{V}_A$ en la segunda ecuación:

$$
\begin{bmatrix} 0.5 - j0.5 & j1 \\ 0 & -0.25 + j1 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_A \\ \mathbf{V}_B \end{bmatrix}
=
\begin{bmatrix} -5 - j10 \\ -5 \end{bmatrix}
$$

*Solución.*
La segunda fila da $\mathbf{V}_B = -5/(-0.25 + j1) = 1.17647 + j4.70588\,\text{V}$, y la primera

$$
\mathbf{V}_A = \frac{-5 - j10 - j1\,\mathbf{V}_B}{0.5 - j0.5} = 10.8824 - j11.4706\,\text{V}
$$

$$
\mathbf{I} = j0.5\,\mathbf{V}_A = 5.73529 + j5.44118 = 7.90569\angle 43.4926^\circ\,\text{A}
$$

*Verificación.*
Balance de potencia compleja.
La fuente de tensión entrega $\tfrac{1}{2}(-j20)\,\mathbf{I}_2^* = 42.6471 + j54.4118\,\text{VA}$, con $\mathbf{I}_2 = (-j20 - \mathbf{V}_A)/2 = -5.44118 - j4.26471\,\text{A}$; la fuente de 5 A, $\tfrac{1}{2}(\mathbf{V}_B - \mathbf{V}_A) \cdot 5 = -24.2647 + j40.4412\,\text{VA}$; la controlada, $\tfrac{1}{2}\mathbf{V}_B(2\mathbf{I})^* = 32.3529 + j20.5882\,\text{VA}$.
En total, $50.7353 + j115.441\,\text{VA}$.
Los resistores disipan $\tfrac{1}{2} \cdot 2 \cdot 6.91333^2 + \tfrac{1}{2} \cdot 4.85071^2/4 = 50.7353\,\text{W}$; el capacitor absorbe $-j62.5$ y el inductor, con $(\mathbf{V}_A - \mathbf{V}_B)/(j1) = -16.1765 - j9.70588\,\text{A}$, $j177.941\,\text{var}$, que suman $j115.441\,\text{var}$.
El problema 10.33 resuelve el mismo circuito por mallas.
La netlist de la caja simula el circuito y da el mismo fasor.
