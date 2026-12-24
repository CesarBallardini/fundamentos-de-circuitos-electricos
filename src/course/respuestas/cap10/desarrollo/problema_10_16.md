*Planteo.*
En la figura 10.65, la fuente de $2\angle 0^\circ\,\text{A}$ sube hacia el nodo $A$ de la izquierda, del que baja el resistor de 5 Ω; la fuente de $3\angle 45^\circ\,\text{A}$ sube hacia el nodo $B$ de la derecha, del que baja la reactancia de $-j3\,\Omega$.
Entre $A$ y $B$ está la reactancia de $j4\,\Omega$, con $\mathbf{V}_x$ marcada bajo ella ($+$ a la izquierda).
Se pide $\mathbf{V}_x = \mathbf{V}_A - \mathbf{V}_B$ con el análisis nodal.

*Ecuaciones.*
Con $1/5 = 0.2$, $1/(j4) = -j0.25$ y $1/(-j3) = j0.333333\,\text{S}$, las LCK en $A$ y en $B$ forman

$$
\begin{bmatrix} 0.2 - j0.25 & j0.25 \\ j0.25 & j0.0833333 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_A \\ \mathbf{V}_B \end{bmatrix}
=
\begin{bmatrix} 2 \\ 3\angle 45^\circ \end{bmatrix},
\qquad
3\angle 45^\circ = 2.12132 + j2.12132\,\text{A}
$$

*Solución.*
El determinante vale $0.0833333 + j0.0166667$, y

$$
\mathbf{V}_A = 5.27997 - j5.41996\,\text{V},
\qquad
\mathbf{V}_B = 9.61593 - j9.19598\,\text{V}
$$

$$
\mathbf{V}_x = \mathbf{V}_A - \mathbf{V}_B = -4.33596 + j3.77602 = 5.74969\angle 138.949^\circ\,\text{V}
$$

*Verificación.*
Superposición: con sólo la fuente de 2 A, la corriente que pasa por $j4\,\Omega$ hacia $B$ es $2 \cdot 5/(5 + j4 - j3) = 2 \cdot 5/(5 + j1)$, y $\mathbf{V}_x' = 1.53846 + j7.69231\,\text{V}$; con sólo la de $3\angle 45^\circ$, la que pasa de $B$ a $A$ es $3\angle 45^\circ \cdot (-j3)/(5 + j1)$, y $\mathbf{V}_x'' = -5.87443 - j3.91628\,\text{V}$.
La suma es $-4.33596 + j3.77602\,\text{V}$.
Balance de potencia: las fuentes entregan $\tfrac{1}{2}(\mathbf{V}_A \cdot 2 + \mathbf{V}_B(3\angle 45^\circ)^*) = 5.7254 - j25.373\,\text{VA}$; el resistor disipa $\tfrac{1}{2} \cdot 7.56664^2/5 = 5.7254\,\text{W}$ y las dos reactancias absorben $-j25.373\,\text{var}$.
La netlist de la caja simula el circuito y da el mismo fasor.
