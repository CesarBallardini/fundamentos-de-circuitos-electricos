*Planteo.*
En la figura 10.82, dos fuentes apiladas a la izquierda definen tres cables horizontales: la de arriba, $120\angle -90^\circ\,\text{V}$, tiene el $+$ en el cable superior $T$ y el $-$ en el medio $M$; la de abajo, $120\angle -30^\circ\,\text{V}$, tiene el $-$ en $M$ y el $+$ en el cable inferior $B$.
Tres impedancias iguales, $\mathbf{Z} = 80 - j35\,\Omega$, unen $T$ con $M$, $M$ con $B$ y $T$ con $B$.
Se piden las corrientes $\mathbf{I}_1$, $\mathbf{I}_2$ e $\mathbf{I}_3$ de los cables superior, medio e inferior, hacia la derecha como marcan las flechas.

*Ecuaciones.*
Tres mallas en sentido horario: $\mathbf{I}_A$ (arriba a la izquierda: la fuente superior y la impedancia $T$–$M$), $\mathbf{I}_B$ (abajo a la izquierda: la fuente inferior y la impedancia $M$–$B$) e $\mathbf{I}_C$ (derecha: las dos impedancias anteriores y la $T$–$B$).
La malla A sube por su fuente de $-$ a $+$; la malla B la sube de $+$ a $-$, una caída de $120\angle -30^\circ$:

$$
\mathbf{Z}(\mathbf{I}_A - \mathbf{I}_C) = 120\angle -90^\circ,
\qquad
\mathbf{Z}(\mathbf{I}_B - \mathbf{I}_C) = -120\angle -30^\circ,
\qquad
\mathbf{Z}(3\mathbf{I}_C - \mathbf{I}_A - \mathbf{I}_B) = 0
$$

Las corrientes de los cables son $\mathbf{I}_1 = \mathbf{I}_A$, $\mathbf{I}_2 = \mathbf{I}_B - \mathbf{I}_A$ e $\mathbf{I}_3 = -\mathbf{I}_B$, que suman cero.

*Solución.*
Con $120\angle -30^\circ = 103.923 - j60\,\text{V}$:

$$
\mathbf{I}_A = -0.264111 - j2.36555\,\text{A},
\qquad
\mathbf{I}_B = -2.18068 - j0.954048\,\text{A},
\qquad
\mathbf{I}_C = -0.81493 - j1.10653\,\text{A}
$$

$$
\mathbf{I}_1 = -0.264111 - j2.36555 = 2.38025\angle -96.3706^\circ\,\text{A}
$$

$$
\mathbf{I}_2 = -1.91657 + j1.4115 = 2.38025\angle 143.629^\circ\,\text{A}
$$

$$
\mathbf{I}_3 = 2.18068 + j0.954048 = 2.38025\angle 23.6294^\circ\,\text{A}
$$

Las tres corrientes tienen el mismo módulo y están separadas 120°.

*Verificación.*
Con $B$ como referencia, $\mathbf{V}_M = -120\angle -30^\circ = 120\angle 150^\circ\,\text{V}$ y $\mathbf{V}_T = \mathbf{V}_M + 120\angle -90^\circ = 120\angle -150^\circ\,\text{V}$: las tres impedancias tienen 120 V, desfasados 120°, como una carga en triángulo equilibrada.
Las corrientes de los cables salen de la LCK en cada extremo izquierdo: $\mathbf{I}_1 = (\mathbf{V}_T - \mathbf{V}_M)/\mathbf{Z} + \mathbf{V}_T/\mathbf{Z}$, $\mathbf{I}_3 = -(\mathbf{V}_M + \mathbf{V}_T)/\mathbf{Z}$ e $\mathbf{I}_2 = \mathbf{V}_M/\mathbf{Z} - (\mathbf{V}_T - \mathbf{V}_M)/\mathbf{Z}$, y dan los mismos fasores.
La netlist de la caja simula el circuito y da las mismas corrientes.
