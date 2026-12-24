*Planteo.*
Es el circuito de la figura 10.30 (problema de práctica 10.10).
La fuente de $20\angle 0^\circ\,\text{V}$ ($+$ arriba) fija el nodo $L$ de la izquierda; de $L$ salen la rama superior de 4 Ω y $j2\,\Omega$ hasta el nodo $a$, y el resistor de 8 Ω hasta el nodo central $N$.
De $N$ sale la rama de 1 Ω y $-j3\,\Omega$ hasta $a$, y la fuente de $4\angle -90^\circ\,\text{A}$ sube desde la línea inferior hacia $N$; entre $a$ y la línea inferior $b$ está la carga de 10 Ω y $-j5\,\Omega$, con $\mathbf{I}_o$ entrando por $a$.
Se pide $\mathbf{I}_o$ con el análisis de lazos.

*Ecuaciones.*
Tres lazos en sentido horario: el 1 (arriba) con la rama de $4 + j2\,\Omega$, la de $1 - j3\,\Omega$ y los 8 Ω; el 2 (abajo a la izquierda) con la fuente de tensión, los 8 Ω y la fuente de corriente; el 3 (abajo a la derecha) con la fuente de corriente, la rama de $1 - j3\,\Omega$ y la carga, de modo que $\mathbf{I}_o = \mathbf{I}_3$.
La fuente de corriente separa los lazos 2 y 3: $\mathbf{I}_3 - \mathbf{I}_2 = -j4$.
El lazo 1 no tiene fuentes, y la supermalla 2–3 sube por la fuente de tensión:

$$
(4 + j2)\,\mathbf{I}_1 + (1 - j3)(\mathbf{I}_1 - \mathbf{I}_3) + 8(\mathbf{I}_1 - \mathbf{I}_2) = 0
$$

$$
8(\mathbf{I}_2 - \mathbf{I}_1) + (1 - j3)(\mathbf{I}_3 - \mathbf{I}_1) + (10 - j5)\,\mathbf{I}_3 = 20
$$

*Solución.*

$$
\begin{bmatrix} 13 - j1 & -8 & -1 + j3 \\ -9 + j3 & 8 & 11 - j8 \\ 0 & -1 & 1 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \\ \mathbf{I}_3 \end{bmatrix}
=
\begin{bmatrix} 0 \\ 20 \\ -j4 \end{bmatrix}
$$

El determinante vale $167 - j69$, y

$$
\mathbf{I}_1 = 1.18959 + j2.04839\,\text{A},
\qquad
\mathbf{I}_2 = 1.96998 + j3.92772\,\text{A}
$$

$$
\mathbf{I}_o = \mathbf{I}_3 = 1.96998 - j0.0722818 = 1.97131\angle -2.10133^\circ\,\text{A}
$$

*Verificación.*
Análisis nodal en $N$ y $a$, con $\mathbf{V}_L = 20\,\text{V}$:

$$
\begin{bmatrix} 0.225 + j0.3 & -0.1 - j0.3 \\ -0.1 - j0.3 & 0.38 + j0.24 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_N \\ \mathbf{V}_a \end{bmatrix}
=
\begin{bmatrix} 2.5 - j4 \\ 4 - j2 \end{bmatrix}
$$

donde $2.5 - j4$ son la corriente de 20 V por los 8 Ω más la fuente, y $4 - j2 = 20/(4 + j2)$.
Da $\mathbf{V}_N = 13.7568 - j15.0346\,\text{V}$ y $\mathbf{V}_a = 19.3384 - j10.5727\,\text{V}$, y $\mathbf{V}_a/(10 - j5) = 1.96998 - j0.0722818\,\text{A}$.
La netlist de la caja simula el circuito y da el mismo fasor.
