*Planteo.*
Es el circuito del problema 10.2 (figura 10.51): la fuente de $4\angle 0^\circ\,\text{V}$ ($+$ arriba), el resistor de 2 Ω en serie y, en derivación, las reactancias de $-j5\,\Omega$ y $j4\,\Omega$, con $\mathbf{V}_o$ sobre la de $j4\,\Omega$ ($+$ arriba).
Se pide $\mathbf{V}_o$ con el análisis de lazo.

*Ecuaciones.*
El lazo 1 (izquierda) recorre la fuente, el resistor y la reactancia de $-j5\,\Omega$; el lazo 2 (derecha), las dos reactancias; ambas corrientes en sentido horario.
La reactancia de $-j5\,\Omega$ es compartida y lleva $\mathbf{I}_1 - \mathbf{I}_2$ hacia abajo:

$$
(2 - j5)\,\mathbf{I}_1 + j5\,\mathbf{I}_2 = 4,
\qquad
j5\,\mathbf{I}_1 + (-j5 + j4)\,\mathbf{I}_2 = 0
$$

*Solución.*
La segunda ecuación da $j5\,\mathbf{I}_1 = j1\,\mathbf{I}_2$, es decir, $\mathbf{I}_2 = 5\,\mathbf{I}_1$; en la primera, $(2 - j5 + j25)\,\mathbf{I}_1 = 4$:

$$
\mathbf{I}_1 = \frac{4}{2 + j20} = 0.019802 - j0.19802\,\text{A},
\qquad
\mathbf{I}_2 = 0.0990099 - j0.990099\,\text{A}
$$

$$
\mathbf{V}_o = j4\,\mathbf{I}_2 = 3.9604 + j0.39604 = 3.98015\angle 5.71059^\circ\,\text{V}
$$

La corriente de la malla 2 es cinco veces la de la malla 1: el paralelo de las dos reactancias está cerca de la resonancia, y la corriente circula entre ellas.

*Verificación.*
El análisis nodal del problema 10.2 da el mismo $\mathbf{V}_o$.
Además, la tensión de la reactancia de $-j5\,\Omega$ es $-j5(\mathbf{I}_1 - \mathbf{I}_2) = -j5(-0.0792079 + j0.792079) = 3.9604 + j0.39604\,\text{V}$, igual a $\mathbf{V}_o$, como corresponde a dos elementos en paralelo.
La netlist de la caja simula el circuito y da los mismos fasores.
