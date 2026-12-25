*Planteo.*
En la figura 11.67, la fuente de 220 V rms y 60 Hz alimenta tres cargas en paralelo: $124\angle 0^\circ\,\Omega$, $20 - j25\,\Omega$ y $90 + j80\,\Omega$.
Se piden la potencia promedio, la potencia reactiva y el factor de potencia del conjunto; con el fasor eficaz $\mathbf{V} = 220\angle 0^\circ\,\text{V}$, cada carga absorbe $\mathbf{S} = \mathbf{V}\mathbf{I}^* = V_{rms}^2/\mathbf{Z}^*$.

*Ecuaciones.*
Las tres cargas tienen la tensión de la fuente, y la potencia compleja total es la suma:

$$
\mathbf{S} = \sum_k \frac{220^2}{\mathbf{Z}_k^*},
\qquad
\text{fp} = \frac{P}{|\mathbf{S}|}
$$

*Solución.*

$$
\mathbf{S}_1 = \frac{48400}{124} = 390.323\,\text{W},
\qquad
\mathbf{S}_2 = \frac{48400}{20 + j25} = 944.39 - j1180.49\,\text{VA},
\qquad
\mathbf{S}_3 = \frac{48400}{90 - j80} = 300.414 + j267.034\,\text{VA}
$$

$$
\mathbf{S} = 1635.13 - j913.453\,\text{VA},
\qquad
|\mathbf{S}| = 1872.98\,\text{VA}
$$

a) $P = 1635.13\,\text{W}$; b) $Q = -913.453\,\text{VAR}$; c) $\text{fp} = 1635.13/1872.98 = 0.87301$, adelantado, porque $Q < 0$ (domina la carga capacitiva).

*Verificación.*
Otro método: la impedancia equivalente de las tres en paralelo es $\mathbf{Z}_{eq} = 22.5597 - j12.6028\,\Omega$, con $\cos(\angle\mathbf{Z}_{eq}) = 0.87301$ y ángulo negativo (adelantado).
La corriente de la fuente, $220/\mathbf{Z}_{eq} = 8.51352\angle 29.1896^\circ\,\text{A}$, da $|\mathbf{S}| = 220 \cdot 8.51352 = 1872.98\,\text{VA}$.
La netlist de la caja simula las tres cargas y da las mismas potencias.
