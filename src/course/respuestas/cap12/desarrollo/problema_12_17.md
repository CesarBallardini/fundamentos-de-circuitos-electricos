*Planteo.*
De una carga balanceada en delta se conoce la corriente de línea $\mathbf{I}_a = 10\angle -25^\circ\,\text{A}$.
Se piden las corrientes de fase $\mathbf{I}_{AB}$, $\mathbf{I}_{BC}$ e $\mathbf{I}_{CA}$, en la secuencia abc de la sección.

*Ecuaciones.*
En una delta balanceada de secuencia abc, la LCK en el vértice A da

$$
\mathbf{I}_a = \mathbf{I}_{AB} - \mathbf{I}_{CA} = \mathbf{I}_{AB}\,(1 - 1\angle 120^\circ) = \sqrt{3}\,\mathbf{I}_{AB}\angle -30^\circ
$$

de modo que $\mathbf{I}_{AB} = \mathbf{I}_a/(\sqrt{3}\angle -30^\circ)$, y las otras dos se giran $-120^\circ$ y $+120^\circ$.

*Solución.*

$$
\mathbf{I}_{AB} = \frac{10\angle -25^\circ}{1.73205\angle -30^\circ} = 5.7735\angle 5^\circ\,\text{A}
$$

$$
\mathbf{I}_{BC} = 5.7735\angle -115^\circ\,\text{A}, \qquad \mathbf{I}_{CA} = 5.7735\angle 125^\circ\,\text{A}
$$

*Verificación.*
LCK en A en forma rectangular: $\mathbf{I}_{AB} = 5.75153 + j0.503194\,\text{A}$ e $\mathbf{I}_{CA} = -3.31155 + j4.72938\,\text{A}$, así que $\mathbf{I}_{AB} - \mathbf{I}_{CA} = 9.06308 - j4.22618 = 10\angle -25^\circ\,\text{A}$, la corriente de línea dada.
El módulo de fase es $10/\sqrt{3} = 5.7735\,\text{A}$, como corresponde a una delta.
