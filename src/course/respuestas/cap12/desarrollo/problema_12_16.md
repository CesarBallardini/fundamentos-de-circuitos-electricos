*Planteo.*
De una carga balanceada en delta, en secuencia positiva (abc), se conoce la corriente de fase $\mathbf{I}_{AC} = 10\angle -30^\circ\,\text{A}$, que circula dentro de la rama de $A$ hacia $C$.
Se piden a) las tres corrientes de línea y b) la impedancia de cada rama si $\mathbf{V}_{AB} = 110\angle 0^\circ\,\text{V}$.

*Ecuaciones.*
Las corrientes de fase de referencia son $\mathbf{I}_{AB}$, $\mathbf{I}_{BC}$ e $\mathbf{I}_{CA}$; en abc, $\mathbf{I}_{BC} = \mathbf{I}_{AB}\angle -120^\circ$ e $\mathbf{I}_{CA} = \mathbf{I}_{AB}\angle 120^\circ$.
La LCK en cada vértice da las corrientes de línea, y la ley de Ohm en la rama AB la impedancia:

$$
\mathbf{I}_a = \mathbf{I}_{AB} - \mathbf{I}_{CA}, \qquad \mathbf{I}_b = \mathbf{I}_{BC} - \mathbf{I}_{AB}, \qquad \mathbf{I}_c = \mathbf{I}_{CA} - \mathbf{I}_{BC}, \qquad \mathbf{Z}_\Delta = \frac{\mathbf{V}_{AB}}{\mathbf{I}_{AB}}
$$

*Solución.*
$\mathbf{I}_{CA} = -\mathbf{I}_{AC} = 10\angle 150^\circ\,\text{A}$, y entonces $\mathbf{I}_{AB} = \mathbf{I}_{CA}\angle -120^\circ = 10\angle 30^\circ\,\text{A}$ e $\mathbf{I}_{BC} = 10\angle -90^\circ\,\text{A}$.
a) En forma rectangular, $\mathbf{I}_{AB} = 8.66025 + j5$, $\mathbf{I}_{BC} = -j10$ e $\mathbf{I}_{CA} = -8.66025 + j5\,\text{A}$:

$$
\mathbf{I}_a = 17.3205\angle 0^\circ\,\text{A}, \qquad \mathbf{I}_b = -8.66025 - j15 = 17.3205\angle -120^\circ\,\text{A}, \qquad \mathbf{I}_c = -8.66025 + j15 = 17.3205\angle 120^\circ\,\text{A}
$$

b)

$$
\mathbf{Z}_\Delta = \frac{110\angle 0^\circ}{10\angle 30^\circ} = 11\angle -30^\circ = 9.52628 - j5.5\,\Omega
$$

*Verificación.*
Relación de la delta balanceada en abc: $\mathbf{I}_a = \sqrt{3}\,\mathbf{I}_{AB}\angle -30^\circ = 17.3205\angle 0^\circ\,\text{A}$, igual a la LCK.
Las tres corrientes de línea suman cero, como en todo sistema de tres conductores.
La impedancia es capacitiva: $\mathbf{I}_{AB}$ adelanta $30^\circ$ a $\mathbf{V}_{AB}$.
