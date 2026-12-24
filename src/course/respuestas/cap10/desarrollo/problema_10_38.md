*Planteo.*
En la figura 10.83, el cable superior $T$ une la fuente de $2\angle 0^\circ\,\text{A}$ de la izquierda (que sube desde el nodo $P$), el resistor de 2 Ω (que baja al nodo central $C$) y el $+$ de la fuente de $10\angle 90^\circ\,\text{V}$ de la derecha, cuyo $-$ está en el nodo $R$.
Entre $P$ y $C$ está la reactancia de $j2\,\Omega$ y entre $C$ y $R$ la de $-j4\,\Omega$; de $P$ y de $R$ bajan resistores de 1 Ω, y la fuente de $4\angle 0^\circ\,\text{A}$ sube desde la línea inferior hacia $C$.
Se pide $\mathbf{I}_o$, la corriente del cable superior que sale del $+$ de la fuente de tensión hacia la izquierda.

*Ecuaciones.*
Cuatro mallas en sentido horario: la 1 (arriba a la izquierda) con la fuente de 2 A, el resistor de 2 Ω y $j2\,\Omega$; la 2 (arriba a la derecha) con el resistor de 2 Ω, la fuente de tensión y $-j4\,\Omega$; la 3 (abajo a la izquierda) con el resistor de 1 Ω, $j2\,\Omega$ y la fuente de 4 A; la 4 (abajo a la derecha) con la fuente de 4 A, $-j4\,\Omega$ y el otro resistor de 1 Ω.
Las fuentes de corriente dan $\mathbf{I}_1 = 2\,\text{A}$ y $\mathbf{I}_4 - \mathbf{I}_3 = 4\,\text{A}$, e $\mathbf{I}_o = -\mathbf{I}_2$.
La malla 2 baja por la fuente de tensión de $+$ a $-$, una caída de $j10\,\text{V}$; la supermalla 3–4 rodea la fuente de 4 A:

$$
2(\mathbf{I}_2 - 2) + j10 - j4(\mathbf{I}_2 - \mathbf{I}_4) = 0,
\qquad
j2(\mathbf{I}_3 - 2) + \mathbf{I}_3 - j4(\mathbf{I}_4 - \mathbf{I}_2) + \mathbf{I}_4 = 0
$$

*Solución.*

$$
\begin{bmatrix} 2 - j4 & 0 & j4 \\ j4 & 1 + j2 & 1 - j4 \\ 0 & -1 & 1 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_2 \\ \mathbf{I}_3 \\ \mathbf{I}_4 \end{bmatrix}
=
\begin{bmatrix} 4 - j10 \\ j4 \\ 4 \end{bmatrix}
$$

El determinante vale $12 - j12$, y

$$
\mathbf{I}_2 = 3.33333 - j0.333333\,\text{A},
\qquad
\mathbf{I}_3 = -3 + j0.333333\,\text{A},
\qquad
\mathbf{I}_4 = 1 + j0.333333\,\text{A}
$$

$$
\mathbf{I}_o = -\mathbf{I}_2 = -3.33333 + j0.333333 = 3.34996\angle 174.289^\circ\,\text{A}
$$

*Verificación.*
Análisis nodal modificado, con la línea inferior como referencia: $\mathbf{V}_P = 3 - j0.333333$, $\mathbf{V}_T = 1 + j10.3333$, $\mathbf{V}_C = 3.66667 + j9.66667$ y $\mathbf{V}_R = 1 + j0.333333\,\text{V}$ ($\mathbf{V}_T - \mathbf{V}_R = j10$).
En el cable superior llegan los 2 A de la izquierda e $\mathbf{I}_o$ desde la fuente, y bajan $(\mathbf{V}_T - \mathbf{V}_C)/2 = -1.33333 + j0.333333\,\text{A}$ por el resistor: $\mathbf{I}_o = -1.33333 + j0.333333 - 2 = -3.33333 + j0.333333\,\text{A}$.
También $\mathbf{I}_4 = \mathbf{V}_R/1$ y $-\mathbf{I}_3 = \mathbf{V}_P/1$, las corrientes de los resistores de 1 Ω.
La netlist de la caja simula el circuito y da el mismo fasor.
