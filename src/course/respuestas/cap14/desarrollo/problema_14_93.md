*Planteo.*
En el circuito de corrimiento de fase de la figura 14.107, la fuente $\mathbf{V}_s$ alimenta dos ramas en paralelo: en una, $R$ arriba y $C$ abajo, con el punto medio $x$; en la otra, $C$ arriba y $R$ abajo, con el punto medio $y$; $\mathbf{V}_o$ se toma entre $x$ ($+$) e $y$ ($-$).
Se pide $\mathbf{H} = \mathbf{V}_o/\mathbf{V}_s$, con $R$ y $C$ literales.

*Ecuaciones.*
Cada rama es un divisor de tensión sin carga (los bornes de salida están abiertos):

$$
\mathbf{V}_x = \frac{1/(sC)}{R + 1/(sC)}\,\mathbf{V}_s = \frac{\mathbf{V}_s}{1 + sRC},
\qquad
\mathbf{V}_y = \frac{R}{R + 1/(sC)}\,\mathbf{V}_s = \frac{sRC}{1 + sRC}\,\mathbf{V}_s
$$

*Solución.*

$$
\mathbf{H}(s) = \frac{\mathbf{V}_x - \mathbf{V}_y}{\mathbf{V}_s} = \frac{1 - sRC}{1 + sRC}
$$

En $s = j\omega$, numerador y denominador tienen el mismo módulo, $\sqrt{1 + \omega^2R^2C^2}$:

$$
|\mathbf{H}| = 1,
\qquad
\phi = -2\arctan(\omega RC)
$$

Es un desfasador (pasatodo): no cambia la amplitud y retrasa la fase de 0° a $-180^\circ$.

*Verificación.*
Casos límite: en cd los capacitores son circuitos abiertos, $\mathbf{V}_x = \mathbf{V}_s$, $\mathbf{V}_y = 0$ y $\mathbf{H} = 1$; a frecuencia muy alta son cortocircuitos, $\mathbf{V}_x = 0$, $\mathbf{V}_y = \mathbf{V}_s$ y $\mathbf{H} = -1$, de módulo 1 también.
En $\omega = 1/(RC)$, $\mathbf{H} = (1 - j)/(1 + j) = -j$: módulo 1 y fase $-90^\circ = -2\arctan 1$.
La netlist de la caja simula el puente con datos supuestos (1 kΩ y 1 µF, en 1 kHz) y da $|\mathbf{H}| = 1$.
