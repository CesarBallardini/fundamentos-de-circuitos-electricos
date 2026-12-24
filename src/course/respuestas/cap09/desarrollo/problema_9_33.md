*Planteo.*
En el esquema, un resistor $R$ y un inductor $L$ en serie están conectados a una fuente de ca de 110 V; la tensión del resistor mide 85 V.
Se pide el módulo de la tensión del inductor, $V_L$.
Los 110 V y los 85 V son módulos (lecturas de un voltímetro), no tensiones que se puedan restar.

*Ecuaciones.*
Con la corriente como referencia, $\mathbf{I} = I\angle 0^\circ$, la tensión del resistor está en fase con ella y la del inductor adelantada $90^\circ$:

$$
\mathbf{V}_R = 85\angle 0^\circ,
\qquad
\mathbf{V}_L = V_L\angle 90^\circ,
\qquad
\mathbf{V}_s = \mathbf{V}_R + \mathbf{V}_L
$$

así que $|\mathbf{V}_s|^2 = V_R^2 + V_L^2$.

*Solución.*

$$
V_L = \sqrt{110^2 - 85^2} = \sqrt{4875} = 69.82\,\text{V}
$$

Restar los módulos, $110 - 85 = 25\,\text{V}$, sería un error: las dos tensiones están en cuadratura.

*Verificación.*
$85 + j69.8212 = 110.000\angle 39.4006^\circ$: la suma fasorial reproduce el módulo de la fuente, que adelanta $39.40^\circ$ a la corriente.
Con datos supuestos ($R = 85\,\Omega$, $I = 1\,\text{A}$), la reactancia sería $\omega L = 69.82\,\Omega$ y $|\mathbf{Z}| = \sqrt{85^2 + 69.82^2} = 110\,\Omega$, que con 1 A da los 110 V de la fuente.
