*Planteo.*
En la figura 10.67, la fuente de $4\angle 45^\circ\,\text{A}$ sube hacia el nodo $A$, del que baja el resistor de 2 Ω con $\mathbf{V}_x$ ($+$ arriba).
De $A$ sale la rama de 8 Ω y $j6\,\Omega$ hasta el nodo $B$, al que la fuente de corriente controlada $2\mathbf{V}_x$ inyecta su corriente desde abajo y del que baja la reactancia de $-j1\,\Omega$.
De $B$ sale la rama de 4 Ω y $j5\,\Omega$ hasta el nodo $C$, del que baja la reactancia de $-j2\,\Omega$ con $\mathbf{V}_o$ ($+$ arriba).
Se pide $\mathbf{V}_o$ con el análisis nodal.

*Ecuaciones.*
Con $\mathbf{V}_x = \mathbf{V}_A$, $\mathbf{Z}_1 = 8 + j6\,\Omega$ ($1/\mathbf{Z}_1 = 0.08 - j0.06\,\text{S}$) y $\mathbf{Z}_2 = 4 + j5\,\Omega$ ($1/\mathbf{Z}_2 = 0.097561 - j0.121951\,\text{S}$), las LCK son

$$
4\angle 45^\circ = \frac{\mathbf{V}_A}{2} + \frac{\mathbf{V}_A - \mathbf{V}_B}{\mathbf{Z}_1},
\qquad
\frac{\mathbf{V}_A - \mathbf{V}_B}{\mathbf{Z}_1} + 2\mathbf{V}_A = \frac{\mathbf{V}_B}{-j1} + \frac{\mathbf{V}_B - \mathbf{V}_C}{\mathbf{Z}_2},
\qquad
\frac{\mathbf{V}_B - \mathbf{V}_C}{\mathbf{Z}_2} = \frac{\mathbf{V}_C}{-j2}
$$

$$
\begin{bmatrix}
0.58 - j0.06 & -0.08 + j0.06 & 0 \\
-2.08 + j0.06 & 0.177561 + j0.818049 & -0.097561 + j0.121951 \\
0 & -0.097561 + j0.121951 & 0.097561 + j0.378049
\end{bmatrix}
\begin{bmatrix} \mathbf{V}_A \\ \mathbf{V}_B \\ \mathbf{V}_C \end{bmatrix}
=
\begin{bmatrix} 2.82843 + j2.82843 \\ 0 \\ 0 \end{bmatrix}
$$

*Solución.*

$$
\mathbf{V}_A = 4.9451 + j2.991\,\text{V},
\qquad
\mathbf{V}_B = 10.0956 - j9.80769\,\text{V}
$$

$$
\mathbf{V}_o = \mathbf{V}_C = -5.56141 - j0.876756 = 5.6301\angle -171.041^\circ\,\text{V}
$$

*Verificación.*
Divisor de tensión en la última rama: $\mathbf{V}_C = \mathbf{V}_B \cdot (-j2)/(4 + j5 - j2) = \mathbf{V}_B(-0.24 - j0.32)$, que con el $\mathbf{V}_B$ hallado da el mismo $\mathbf{V}_o$.
Balance de potencia compleja: las fuentes entregan $\tfrac{1}{2}\mathbf{V}_A(4\angle 45^\circ)^* + \tfrac{1}{2}\mathbf{V}_B(2\mathbf{V}_A)^* = 31.8124 - j81.4595\,\text{VA}$; los resistores disipan 31.8124 W y las reactancias absorben $-81.4595\,\text{var}$.
La netlist de la caja simula el circuito y da el mismo fasor.
