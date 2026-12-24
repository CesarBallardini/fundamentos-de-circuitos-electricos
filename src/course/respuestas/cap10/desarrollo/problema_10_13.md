*Planteo.*
En la figura 10.62, la fuente de $40\angle 30^\circ\,\text{V}$ ($+$ arriba) llega al nodo $B$ por la reactancia de $-j2\,\Omega$; de $B$ baja el resistor de 3 Ω, con $\mathbf{V}_x$ ($+$ arriba).
De $B$ sale la rama de 8 Ω y $j6\,\Omega$ en serie hasta el nodo $C$, del que baja el resistor de 10 Ω y al que la fuente de $5\angle 0^\circ\,\text{A}$ inyecta su corriente desde abajo.
Se pide $\mathbf{V}_x$, con el método que se elija; aquí, análisis nodal.

*Ecuaciones.*
Con $\mathbf{V}_x = \mathbf{V}_B$, $40\angle 30^\circ = 34.641 + j20\,\text{V}$, $1/(-j2) = j0.5\,\text{S}$ y $1/(8 + j6) = 0.08 - j0.06\,\text{S}$, las LCK en $B$ y en $C$ son

$$
\frac{40\angle 30^\circ - \mathbf{V}_B}{-j2} = \frac{\mathbf{V}_B}{3} + \frac{\mathbf{V}_B - \mathbf{V}_C}{8 + j6},
\qquad
\frac{\mathbf{V}_B - \mathbf{V}_C}{8 + j6} + 5 = \frac{\mathbf{V}_C}{10}
$$

$$
\begin{bmatrix} 0.413333 + j0.44 & -0.08 + j0.06 \\ -0.08 + j0.06 & 0.18 - j0.06 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_B \\ \mathbf{V}_C \end{bmatrix}
=
\begin{bmatrix} -10 + j17.3205 \\ 5 \end{bmatrix}
$$

donde $-10 + j17.3205 = 40\angle 30^\circ/(-j2)$ es la corriente de la fuente de tensión transformada.

*Solución.*

$$
\mathbf{V}_x = \mathbf{V}_B = 13.3852 + j26.1331 = 29.3615\angle 62.8788^\circ\,\text{V},
\qquad
\mathbf{V}_C = 36.0481 + j19.169\,\text{V}
$$

*Verificación.*
Superposición.
Sólo la fuente de tensión: el nodo $B$ ve $3 \parallel (18 + j6) = 2.60377 + j0.113208\,\Omega$, y el divisor da $\mathbf{V}_x' = 40\angle 30^\circ \cdot (2.60377 + j0.113208)/(-j2 + 2.60377 + j0.113208) = 11.9253 + j30.1477\,\text{V}$.
Sólo la fuente de corriente: los 5 A se reparten entre el resistor de 10 Ω y la rama $8 + j6 + 3 \parallel (-j2)$, con $3 \parallel (-j2) = 0.923077 - j1.38462\,\Omega$; la parte que va a $B$ es $5 \cdot 10/(18.923077 + j4.61538)$ y da $\mathbf{V}_x'' = 1.45985 - j4.0146\,\text{V}$.
La suma, $13.3852 + j26.1331\,\text{V}$, es el resultado.
La netlist de la caja simula el circuito y da el mismo fasor.
