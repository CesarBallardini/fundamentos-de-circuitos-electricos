*Planteo.*
En la figura 12.52, tres generadores de 230 V eficaces forman una fuente en delta: $230\angle 0^\circ$ de $b$ a $a$ ($+$ en $a$), $230\angle -120^\circ$ de $c$ a $b$ ($+$ en $b$) y $230\angle 120^\circ$ de $a$ a $c$ ($+$ en $c$), es decir, $\mathbf{V}_{ab}$, $\mathbf{V}_{bc}$ y $\mathbf{V}_{ca}$ en secuencia abc.
Sin impedancia de línea, alimentan una delta con $\mathbf{Z}_L = 10 + j8\,\Omega$ por rama.
Se piden a) la corriente $\mathbf{I}_{AC}$, de $A$ a $C$ en la rama AC, y b) la corriente de línea $\mathbf{I}_b$.

*Ecuaciones.*
Cada rama de la carga queda sobre la tensión de línea de sus vértices, con $\mathbf{Z}_L = 12.8062\angle 38.6598^\circ\,\Omega$:

$$
\mathbf{I}_{AC} = \frac{\mathbf{V}_{AC}}{\mathbf{Z}_L}, \quad \mathbf{V}_{AC} = -\mathbf{V}_{ca}, \qquad
\mathbf{I}_b = \mathbf{I}_{BC} - \mathbf{I}_{AB}, \quad \mathbf{I}_{AB} = \frac{\mathbf{V}_{ab}}{\mathbf{Z}_L}, \quad \mathbf{I}_{BC} = \frac{\mathbf{V}_{bc}}{\mathbf{Z}_L}
$$

*Solución.*
a) $\mathbf{V}_{AC} = -230\angle 120^\circ = 230\angle -60^\circ\,\text{V}$ y

$$
\mathbf{I}_{AC} = \frac{230\angle -60^\circ}{12.8062\angle 38.6598^\circ} = 17.96\angle -98.6598^\circ = -2.70419 - j17.7552\,\text{A}
$$

b) $\mathbf{I}_{AB} = 17.96\angle -38.6598^\circ = 14.0244 - j11.2195\,\text{A}$ e $\mathbf{I}_{BC} = 17.96\angle -158.660^\circ = -16.7286 - j6.53572\,\text{A}$:

$$
\mathbf{I}_b = -30.7530 + j4.68379 = 31.1076\angle 171.340^\circ\,\text{A}
$$

*Verificación.*
Relación de la delta balanceada: $\mathbf{I}_b = \sqrt{3}\,\mathbf{I}_{BC}\angle -30^\circ = 31.1076\angle (-158.660^\circ - 30^\circ) = 31.1076\angle 171.340^\circ\,\text{A}$.
$\mathbf{I}_{AC}$ es la opuesta de $\mathbf{I}_{CA} = \mathbf{I}_{AB}\angle 120^\circ = 17.96\angle 81.3402^\circ\,\text{A}$.
Potencia: las ramas disipan $3 \cdot 17.96^2 \cdot 10 = 9676.83\,\text{W}$, igual a $\sqrt{3} \cdot 230 \cdot 31.1076 \cdot \cos 38.6598^\circ$.
La netlist de la caja simula las dos deltas.
