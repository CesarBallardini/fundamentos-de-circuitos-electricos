*Planteo.*
En la figura 14.68, la fuente $v_i(t)$ ($+$ arriba) alimenta el capacitor $C$, en serie por arriba, y el resistor $R$, a la derecha, sobre el que se toma $v_o(t)$ ($+$ arriba).
Se pide $\mathbf{H}(\omega) = \mathbf{V}_o/\mathbf{V}_i$ en función de $\omega_0 = 1/RC$.

*Ecuaciones.*
La misma corriente recorre $C$ y $R$, de modo que la salida es un divisor de tensión entre la impedancia $1/(j\omega C)$ y $R$:

$$
\mathbf{H}(\omega) = \frac{R}{R + \dfrac{1}{j\omega C}}
$$

*Solución.*
Al multiplicar numerador y denominador por $j\omega C$ y escribir $RC = 1/\omega_0$:

$$
\mathbf{H}(\omega) = \frac{j\omega RC}{1 + j\omega RC} = \frac{j\omega/\omega_0}{1 + j\omega/\omega_0}
$$

Tiene un cero en el origen y un polo en $\omega_0$: es un pasaaltas de primer orden.

*Verificación.*
Casos límite: con $\omega \to 0$ el capacitor es un circuito abierto, no circula corriente y $\mathbf{H} \to 0$; con $\omega \to \infty$ es un cortocircuito, $v_o = v_i$ y $\mathbf{H} \to 1$, los dos valores de la fórmula.
En $\omega = \omega_0$ la fórmula da $j/(1 + j)$, de módulo $1/\sqrt{2}$ y fase $45^\circ$: el módulo de la reactancia del capacitor iguala a $R$, y la tensión de $R$ adelanta $45^\circ$ a la de la fuente, como corresponde a un circuito capacitivo.
