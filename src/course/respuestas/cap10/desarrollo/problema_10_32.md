*Planteo.*
En la figura 10.80, la fuente de $4\angle -30^\circ\,\text{A}$ sube hacia el nodo $A$, del que baja el resistor de 2 Ω con $\mathbf{V}_o$ ($+$ arriba); de $A$ sale la reactancia de $j4\,\Omega$ hasta el nodo $B$.
De $B$ bajan la fuente de tensión controlada $3\mathbf{V}_o$, con el $-$ arriba, y la reactancia de $-j2\,\Omega$, con $\mathbf{I}_o$ hacia abajo.
Se piden $\mathbf{V}_o$ e $\mathbf{I}_o$ con el análisis de mallas.

*Ecuaciones.*
Tres mallas en sentido horario: la 1 tiene la fuente de corriente en su borde exterior, así que $\mathbf{I}_1 = 4\angle -30^\circ = 3.4641 - j2\,\text{A}$; la 2 recorre el resistor, la reactancia de $j4\,\Omega$ y la fuente controlada; la 3, la fuente controlada y la reactancia de $-j2\,\Omega$, con $\mathbf{I}_o = \mathbf{I}_3$.
El resistor lleva $\mathbf{I}_1 - \mathbf{I}_2$ hacia abajo, de modo que $\mathbf{V}_o = 2(\mathbf{I}_1 - \mathbf{I}_2)$.
La malla 2 baja por la fuente controlada de $-$ a $+$, una subida de $3\mathbf{V}_o$; la malla 3 la sube de $+$ a $-$, una caída:

$$
2(\mathbf{I}_2 - \mathbf{I}_1) + j4\,\mathbf{I}_2 - 3\mathbf{V}_o = 0,
\qquad
3\mathbf{V}_o - j2\,\mathbf{I}_3 = 0
$$

*Solución.*
Al sustituir $\mathbf{V}_o$ en la primera: $2(\mathbf{I}_2 - \mathbf{I}_1) + j4\,\mathbf{I}_2 + 6(\mathbf{I}_2 - \mathbf{I}_1) = 0$, es decir, $(8 + j4)\,\mathbf{I}_2 = 8\,\mathbf{I}_1$:

$$
\mathbf{I}_2 = \frac{8}{8 + j4}\,\mathbf{I}_1 = (0.8 - j0.4)\,\mathbf{I}_1 = 1.97128 - j2.98564\,\text{A}
$$

$$
\mathbf{V}_o = 2(\mathbf{I}_1 - \mathbf{I}_2) = 2.98564 + j1.97128 = 3.57771\angle 33.4349^\circ\,\text{V}
$$

$$
\mathbf{I}_o = \mathbf{I}_3 = \frac{3\mathbf{V}_o}{j2} = 2.95692 - j4.47846 = 5.36656\angle -56.5651^\circ\,\text{A}
$$

*Verificación.*
Análisis nodal: la fuente controlada fija $\mathbf{V}_B = -3\mathbf{V}_A$ (su $-$ está arriba), y la LCK en $A$ es $4\angle -30^\circ = \mathbf{V}_A/2 + (\mathbf{V}_A + 3\mathbf{V}_A)/(j4) = \mathbf{V}_A(0.5 - j1)$, de donde $\mathbf{V}_A = 2.98564 + j1.97128\,\text{V} = \mathbf{V}_o$.
Entonces $\mathbf{I}_o = \mathbf{V}_B/(-j2) = -3\mathbf{V}_o/(-j2) = 2.95692 - j4.47846\,\text{A}$.
La netlist de la caja simula el circuito y da los mismos fasores.
