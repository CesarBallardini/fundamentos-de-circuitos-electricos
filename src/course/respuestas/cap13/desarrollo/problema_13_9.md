*Planteo.*
En la figura 13.78, la fuente $8\angle 30^\circ\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 2 Ω, la bobina de $j4\,\Omega$ de la izquierda, con el punto abajo.
Está acoplada ($j1\,\Omega$) con la bobina de $j4\,\Omega$ de la derecha, también con el punto abajo; de su borne superior, el resistor de 2 Ω (con $\mathbf{V}_x$, $+$ a la izquierda) llega al nodo del capacitor de $-j1\,\Omega$ y de la fuente de $2\angle 0^\circ\,\text{A}$, cuya flecha sube.
Se pide $\mathbf{V}_x$.

*Ecuaciones.*
Mallas horarias: $\mathbf{I}_1$ en el primario, $\mathbf{I}_2$ en la malla de la bobina de la derecha, del resistor y del capacitor, e $\mathbf{I}_3$ en la de la fuente de corriente.
$\mathbf{I}_1$ baja por la bobina de la izquierda y sale por su punto; $\mathbf{I}_2$ sube por la de la derecha y entra por el suyo: la mutua lleva $-j1\,\Omega$.
La fuente de corriente fija $\mathbf{I}_3 = -2\,\text{A}$ (su flecha sube y la malla horaria baja por ella), y el capacitor lleva $\mathbf{I}_2 - \mathbf{I}_3$ hacia abajo:

$$
(2 + j4)\,\mathbf{I}_1 - j1\,\mathbf{I}_2 = 8\angle 30^\circ,
\qquad
-j1\,\mathbf{I}_1 + (j4 + 2)\,\mathbf{I}_2 - j1(\mathbf{I}_2 - \mathbf{I}_3) = 0
$$

Con $\mathbf{I}_3 = -2$, la segunda queda $-j\mathbf{I}_1 + (2 + j3)\,\mathbf{I}_2 = j2$; además $\mathbf{V}_x = 2\,\mathbf{I}_2$.

*Solución.*
Con $8\angle 30^\circ = 6.92820 + j4$:

$$
\begin{bmatrix} 2 + j4 & -j1 \\ -j1 & 2 + j3 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \end{bmatrix}
=
\begin{bmatrix} 6.92820 + j4 \\ j2 \end{bmatrix}
$$

$$
\mathbf{I}_1 = 1.64894 - j0.814212\,\text{A},
\qquad
\mathbf{I}_2 = 0.967326 + j0.37348\,\text{A}
$$

$$
\mathbf{V}_x = 2\,\mathbf{I}_2 = 1.93465 + j0.74696 = 2.07384\angle 21.1113^\circ\,\text{V}
$$

*Verificación.*
Balance de potencia (fasores de pico).
La tensión del capacitor, $+$ arriba, es $-j1(\mathbf{I}_2 + 2) = 0.37348 - j2.96733\,\text{V}$, la misma de la fuente de corriente.
La fuente de tensión entrega $\tfrac{1}{2}(8\angle 30^\circ)\,\mathbf{I}_1^* = 4.08366 + j6.11839\,\text{VA}$ y la de corriente, $\tfrac{1}{2}(0.37348 - j2.96733) \cdot 2 = 0.373480 - j2.96733\,\text{VA}$: en total, $4.45714 + j3.15106\,\text{VA}$.
Los dos resistores disipan $\tfrac{1}{2} \cdot 2(1.83900^2 + 1.03692^2) = 4.45714\,\text{W}$, y las bobinas y el capacitor absorben $3.15106\,\text{var}$.
Primario y secundario no tienen conexión eléctrica: $\mathbf{V}_x$ no depende de unir sus referencias.
La netlist de la caja simula el circuito y da el mismo fasor.
