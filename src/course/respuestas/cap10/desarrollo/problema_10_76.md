*Planteo.*
En la figura 10.119, la fuente de $2\angle 30^\circ\,\text{V}$ ($+$ arriba) llega por la reactancia de $-j4\,\text{k}\Omega$ al nodo $M$; de $M$ salen el resistor de 10 kΩ hasta el nodo $P$ y el de 20 kΩ hasta la salida, con $\mathbf{I}_o$ hacia la salida.
De $P$ baja la reactancia de $-j2\,\text{k}\Omega$, y $P$ es la entrada no inversora de un seguidor de tensión, así que $\mathbf{V}_o = \mathbf{V}_P$.
Se piden $\mathbf{V}_o$ e $\mathbf{I}_o$.

*Ecuaciones.*
LCK en $M$ y en $P$ (la entrada no toma corriente), con $\mathbf{V}_P = \mathbf{V}_o$:

$$
\frac{2\angle 30^\circ - \mathbf{V}_M}{-j4\,\text{k}} = \frac{\mathbf{V}_M - \mathbf{V}_o}{10\,\text{k}} + \frac{\mathbf{V}_M - \mathbf{V}_o}{20\,\text{k}},
\qquad
\frac{\mathbf{V}_M - \mathbf{V}_o}{10\,\text{k}} = \frac{\mathbf{V}_o}{-j2\,\text{k}}
$$

En milisiemens:

$$
\begin{bmatrix} 0.15 + j0.25 & -0.15 \\ -0.1 & 0.1 + j0.5 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_M \\ \mathbf{V}_o \end{bmatrix}
=
\begin{bmatrix} -0.25 + j0.433013 \\ 0 \end{bmatrix}
$$

*Solución.*
La segunda fila da $\mathbf{V}_M = (1 + j5)\mathbf{V}_o$, y la primera, $\mathbf{V}_o[(0.15 + j0.25)(1 + j5) - 0.15] = -0.25 + j0.433013$:

$$
\mathbf{V}_o = 0.290932 - j0.113665 = 0.312348\angle -21.3402^\circ\,\text{V}
$$

$\mathbf{V}_M = 0.859255 + j1.34099\,\text{V}$, y

$$
\mathbf{I}_o = \frac{\mathbf{V}_M - \mathbf{V}_o}{20\,\text{k}} = 0.0284162 + j0.0727329\,\text{mA} = 0.0780869\angle 68.6598^\circ\,\text{mA}
$$

*Verificación.*
LCK en $M$ con las corrientes de cada rama: la fuente entrega $(2\angle 30^\circ - \mathbf{V}_M)/(-j4\,\text{k}) = 0.0852485 + j0.218199\,\text{mA}$, por los 10 kΩ pasan $0.0568324 + j0.145466\,\text{mA}$ (la misma corriente que baja por $-j2\,\text{k}\Omega$, $\mathbf{V}_o/(-j2\,\text{k})$) y por los 20 kΩ, $\mathbf{I}_o$; la suma de las dos últimas es la primera.
La netlist de la caja simula el circuito con el amplificador como fuente controlada.
