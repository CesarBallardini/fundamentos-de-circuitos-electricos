*Planteo.*
En la figura 11.73, la fuente $8\angle -20^\circ\,\text{V}$ ($+$ arriba) tiene en paralelo dos ramas: el capacitor de $-j3\,\Omega$ en serie con el resistor de 4 Ω, y el inductor de $j5\,\Omega$.
Se pide la potencia compleja que absorbe cada elemento, con la convención pasiva (la de la fuente resulta negativa si entrega).
El fasor sin rótulo se toma eficaz, como hace el libro desde la sección 11.4: $\mathbf{S} = \mathbf{V}\mathbf{I}^*$; con el fasor de pico las potencias son la mitad.

*Ecuaciones.*
Cada rama tiene aplicada la tensión de la fuente, $\mathbf{V}$:

$$
\mathbf{I}_1 = \frac{\mathbf{V}}{4 - j3},
\qquad
\mathbf{I}_2 = \frac{\mathbf{V}}{j5},
\qquad
\mathbf{S}_Z = I_{rms}^2\,\mathbf{Z},
\qquad
\mathbf{S}_{fuente} = -\mathbf{V}(\mathbf{I}_1 + \mathbf{I}_2)^*
$$

*Solución.*
$|4 - j3| = 5$ y $|j5| = 5$, así que las dos corrientes tienen módulo $8/5 = 1.6\,\text{A}$:

$$
\mathbf{I}_1 = 1.6\angle 16.8699^\circ\,\text{A},
\qquad
\mathbf{I}_2 = 1.6\angle -110^\circ\,\text{A},
\qquad
\mathbf{I} = \mathbf{I}_1 + \mathbf{I}_2 = 1.43108\angle -46.5651^\circ\,\text{A}
$$

Capacitor: $\mathbf{S} = 1.6^2(-j3) = -j7.68\,\text{VA}$.
Resistor de 4 Ω: $\mathbf{S} = 1.6^2 \cdot 4 = 10.24\,\text{VA}$.
Inductor: $\mathbf{S} = 1.6^2(j5) = j12.8\,\text{VA}$.
Fuente: $\mathbf{S} = -8\angle -20^\circ \cdot 1.43108\angle 46.5651^\circ = -11.4487\angle 26.5651^\circ = -10.24 - j5.12\,\text{VA}$.

*Verificación.*
La suma de las cuatro potencias absorbidas es $-10.24 - j5.12 - j7.68 + 10.24 + j12.8 = 0$: la potencia compleja se conserva.
Por otro camino, la impedancia que ve la fuente es $(4 - j3) \parallel j5 = 5 + j2.5\,\Omega$, y $V_{rms}^2/\mathbf{Z}^* = 64/(5 - j2.5) = 10.24 + j5.12\,\text{VA}$, lo que entrega la fuente.
La netlist de la caja simula el circuito y da las mismas cuatro potencias.
