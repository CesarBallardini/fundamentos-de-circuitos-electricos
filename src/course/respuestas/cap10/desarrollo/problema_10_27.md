*Planteo.*
En la figura 10.75, la fuente de $40\angle 30^\circ\,\text{V}$ ($+$ arriba) y la reactancia de $j10\,\Omega$ forman el lazo 1 con la reactancia central de $-j20\,\Omega$; ésta, el resistor de 40 Ω y la fuente de $50\angle 0^\circ\,\text{V}$ ($+$ arriba) forman el lazo 2.
Se piden las corrientes de lazo $\mathbf{I}_1$ e $\mathbf{I}_2$, ambas en sentido horario.

*Ecuaciones.*
La reactancia central es compartida; el lazo 1 sale por el $+$ de su fuente, que es una subida, y el lazo 2 entra por el $+$ de la suya, que es una caída:

$$
(j10 - j20)\,\mathbf{I}_1 - (-j20)\,\mathbf{I}_2 = 40\angle 30^\circ,
\qquad
-(-j20)\,\mathbf{I}_1 + (40 - j20)\,\mathbf{I}_2 = -50
$$

$$
\begin{bmatrix} -j10 & j20 \\ j20 & 40 - j20 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \end{bmatrix}
=
\begin{bmatrix} 34.641 + j20 \\ -50 \end{bmatrix}
$$

*Solución.*
El determinante vale $(-j10)(40 - j20) - (j20)^2 = 200 - j400$, y con la regla de Cramer

$$
\mathbf{I}_1 = -0.428719 + j4.67846 = 4.69806\angle 95.2358^\circ\,\text{A}
$$

$$
\mathbf{I}_2 = 0.785641 + j0.60718 = 0.992924\angle 37.6985^\circ\,\text{A}
$$

*Verificación.*
Análisis nodal en el nodo superior del capacitor: $(40\angle 30^\circ - \mathbf{V})/(j10) + (50 - \mathbf{V})/40 = \mathbf{V}/(-j20)$ da $\mathbf{V} = 81.4256 + j24.2872\,\text{V}$.
Con esa tensión, $\mathbf{I}_1 = (40\angle 30^\circ - \mathbf{V})/(j10)$ e $\mathbf{I}_2 = (\mathbf{V} - 50)/40$ dan los mismos fasores, y $-j20(\mathbf{I}_1 - \mathbf{I}_2) = \mathbf{V}$.
La netlist de la caja simula el circuito y da las mismas corrientes.
