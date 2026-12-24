*Planteo.*
Es el circuito de la figura 10.28 (ejemplo 10.10).
La fuente de $40\angle 90^\circ\,\text{V}$ ($+$ arriba) está abajo a la izquierda, entre la línea inferior $b$ y un nodo $P$; de $P$ sube el resistor de 5 Ω hasta el cable superior $a$ y sale la rama de 8 Ω y $-j2\,\Omega$ hasta el nodo central $M$.
De $M$ baja la rama de 10 Ω y $j4\,\Omega$ hasta $b$, y sube la fuente de $3\angle 0^\circ\,\text{A}$ hasta $a$; entre $a$ y $b$ está la carga de 20 Ω y $j15\,\Omega$, con $\mathbf{I}_o$ hacia abajo.
Se pide $\mathbf{I}_o$ con el análisis de lazos.

*Ecuaciones.*
Tres lazos en sentido horario: el 1 (abajo a la izquierda) con la fuente de tensión, $8 - j2\,\Omega$ y $10 + j4\,\Omega$; el 2 (arriba a la izquierda) con los 5 Ω, la fuente de corriente y $8 - j2\,\Omega$; el 3 (derecha) con la fuente de corriente, la carga y $10 + j4\,\Omega$, de modo que $\mathbf{I}_o = \mathbf{I}_3$.
La fuente de corriente separa los lazos 2 y 3 y sube por su rama $\mathbf{I}_3 - \mathbf{I}_2 = 3$.
El lazo 1 sube por la fuente de tensión, y la supermalla 2–3 la rodea:

$$
(8 - j2)(\mathbf{I}_1 - \mathbf{I}_2) + (10 + j4)(\mathbf{I}_1 - \mathbf{I}_3) = j40
$$

$$
5\,\mathbf{I}_2 + (8 - j2)(\mathbf{I}_2 - \mathbf{I}_1) + (10 + j4)(\mathbf{I}_3 - \mathbf{I}_1) + (20 + j15)\,\mathbf{I}_3 = 0
$$

*Solución.*

$$
\begin{bmatrix} 18 + j2 & -8 + j2 & -10 - j4 \\ -18 - j2 & 13 - j2 & 30 + j19 \\ 0 & -1 & 1 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \\ \mathbf{I}_3 \end{bmatrix}
=
\begin{bmatrix} j40 \\ 0 \\ 3 \end{bmatrix}
$$

El determinante vale $420 + j320$, y

$$
\mathbf{I}_1 = 0.110473 + j3.5825\,\text{A},
\qquad
\mathbf{I}_2 = -1.85294 + j0.911765\,\text{A}
$$

$$
\mathbf{I}_o = \mathbf{I}_3 = 1.14706 + j0.911765 = 1.46528\angle 38.4802^\circ\,\text{A}
$$

*Verificación.*
Análisis nodal en $a$: el nodo $P$ está fijo en $j40\,\text{V}$, y en $a$ entran los 3 A de la fuente y la corriente de los 5 Ω, $(j40 - \mathbf{V}_a)/5$, que salen por la carga:

$$
\mathbf{V}_a\left(\frac{1}{5} + \frac{1}{20 + j15}\right) = j8 + 3
\quad\Rightarrow\quad
\mathbf{V}_a = \frac{3 + j8}{0.232 - j0.024} = 9.26471 + j35.4412\,\text{V}
$$

y $\mathbf{I}_o = \mathbf{V}_a/(20 + j15) = 1.14706 + j0.911765\,\text{A}$.
El ejemplo 10.10 obtiene el equivalente de Norton entre $a$ y $b$, $\mathbf{I}_N = 3 + j8\,\text{A}$ con 5 Ω, y el divisor de corriente $5(3 + j8)/(25 + j15) = 1.14706 + j0.911765\,\text{A}$ da la misma corriente.
La netlist de la caja simula el circuito y da el mismo fasor.
