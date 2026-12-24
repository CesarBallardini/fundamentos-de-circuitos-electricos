*Planteo.*
En la figura 9.52, la fuente de $5\angle 0^\circ\,\text{A}$ (flecha hacia arriba) inyecta su corriente, a través del resistor de 2 Ω, en un nodo $b$ del que baja la reactancia de $-j2\,\Omega$ y sale la de $j4\,\Omega$ hacia otro nodo, $c$; de $c$ bajan $-j2\,\Omega$ y el resistor de 2 Ω, por el que baja $\mathbf{I}_o$.
Se pide $\mathbf{I}_o$.

*Ecuaciones.*
El resistor de 2 Ω en serie con la fuente de corriente no cambia la corriente que llega a $b$: son 5 A.
La rama que sale de $b$ por $j4\,\Omega$ termina en $\mathbf{Z}_c = -j2 \parallel 2 = 1 - j1\,\Omega$; dos divisores de corriente dan

$$
\mathbf{I}_1 = 5\,\frac{-j2}{-j2 + j4 + \mathbf{Z}_c},
\qquad
\mathbf{I}_o = \mathbf{I}_1\,\frac{-j2}{-j2 + 2}
$$

*Solución.*
$-j2 + j4 + 1 - j1 = 1 + j1\,\Omega$, así que

$$
\mathbf{I}_1 = \frac{-j10}{1 + j} = -5 - j5\,\text{A},
\qquad
\mathbf{I}_o = \frac{(-5 - j5)(-j2)}{2 - j2} = \frac{-10 + j10}{2 - j2} = -5\,\text{A}
$$

Es decir, $\mathbf{I}_o = 5\angle 180^\circ\,\text{A}$: por el resistor sube una corriente igual a la de la fuente.

*Verificación.*
Análisis nodal en $b$ y $c$:

$$
\mathbf{V}_b\left(\frac{1}{-j2} + \frac{1}{j4}\right) - \frac{\mathbf{V}_c}{j4} = 5,
\qquad
-\frac{\mathbf{V}_b}{j4} + \mathbf{V}_c\left(\frac{1}{j4} + \frac{1}{-j2} + \frac{1}{2}\right) = 0
$$

da $\mathbf{V}_b = 10 - j20\,\text{V}$ y $\mathbf{V}_c = -10\,\text{V}$, de modo que $\mathbf{I}_o = \mathbf{V}_c/2 = -5\,\text{A}$.
La netlist de la caja simula la red a 1 rad/s y da la misma corriente.
