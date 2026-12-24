*Planteo.*
Es el circuito del problema 10.15 (figura 10.64): la fuente de $20\angle -90^\circ\,\text{V}$ ($+$ arriba) y el resistor de 2 Ω hasta el nodo $A$, del que baja la reactancia de $-j2\,\Omega$ con $\mathbf{I}$ hacia abajo; entre $A$ y $B$, la reactancia de $j1\,\Omega$ y, por arriba, la fuente de $5\angle 0^\circ\,\text{A}$ de $A$ hacia $B$; de $B$ bajan la fuente controlada $2\mathbf{I}$ (flecha hacia arriba) y el resistor de 4 Ω.
Se pide $\mathbf{I}$ con el análisis de lazos.

*Ecuaciones.*
Cuatro lazos en sentido horario: el 1 (izquierda) con la fuente de tensión, los 2 Ω y $-j2\,\Omega$; el 2 (arriba) entre la fuente de 5 A y la reactancia de $j1\,\Omega$; el 3 (centro) con $-j2\,\Omega$, $j1\,\Omega$ y la fuente controlada; el 4 (derecha) con la fuente controlada y los 4 Ω.
La fuente de 5 A está en el borde exterior del lazo 2 y apunta en su sentido: $\mathbf{I}_2 = 5\,\text{A}$.
La fuente controlada está entre los lazos 3 y 4 y sube por su rama la corriente $\mathbf{I}_4 - \mathbf{I}_3$; con $\mathbf{I} = \mathbf{I}_1 - \mathbf{I}_3$, la restricción es

$$
\mathbf{I}_4 - \mathbf{I}_3 = 2(\mathbf{I}_1 - \mathbf{I}_3)
$$

El lazo 1 sale por el $+$ de su fuente, y la supermalla 3–4 rodea la fuente controlada:

$$
2\,\mathbf{I}_1 - j2(\mathbf{I}_1 - \mathbf{I}_3) = -j20,
\qquad
-j2(\mathbf{I}_3 - \mathbf{I}_1) + j1(\mathbf{I}_3 - 5) + 4\,\mathbf{I}_4 = 0
$$

*Solución.*
En forma matricial, con las incógnitas $\mathbf{I}_1$, $\mathbf{I}_3$ e $\mathbf{I}_4$:

$$
\begin{bmatrix} 2 - j2 & j2 & 0 \\ j2 & -j1 & 4 \\ -2 & 1 & 1 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_3 \\ \mathbf{I}_4 \end{bmatrix}
=
\begin{bmatrix} -j20 \\ j5 \\ 0 \end{bmatrix}
$$

El determinante vale $-6 - j10$, y

$$
\mathbf{I}_1 = -5.44118 - j4.26471\,\text{A},
\qquad
\mathbf{I}_3 = -11.1765 - j9.70588\,\text{A},
\qquad
\mathbf{I}_4 = 0.294118 + j1.17647\,\text{A}
$$

$$
\mathbf{I} = \mathbf{I}_1 - \mathbf{I}_3 = 5.73529 + j5.44118 = 7.90569\angle 43.4926^\circ\,\text{A}
$$

*Verificación.*
El análisis nodal del problema 10.15 da el mismo $\mathbf{I}$, y las demás corrientes coinciden con las suyas: $\mathbf{I}_1$ es la corriente del resistor de 2 Ω, $\mathbf{I}_4 = \mathbf{V}_B/4$ la del resistor de 4 Ω, e $\mathbf{I}_3 - 5 = -16.1765 - j9.70588\,\text{A}$ la de la reactancia de $j1\,\Omega$.
La restricción se cumple: $\mathbf{I}_4 - \mathbf{I}_3 = 11.4706 + j10.8824 = 2\mathbf{I}$.
La netlist de la caja simula el circuito y da el mismo fasor.
