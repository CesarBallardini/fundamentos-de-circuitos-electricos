*Planteo.*
En la figura 14.71 a), la bobina $L$ va en serie por arriba, y a la salida quedan en paralelo el capacitor $C$ y el resistor $R$, sobre los que se toma $\mathbf{V}_o$.
En la b), el capacitor $C$ va en serie por arriba, y a la salida baja la rama de $R$ y $L$ en serie, cuya tensión es $\mathbf{V}_o$.
Se pide $\mathbf{H}(\omega) = \mathbf{V}_o/\mathbf{V}_i$ de cada uno, con los bornes de salida abiertos.

*Ecuaciones.*
Cada circuito es un divisor de tensión entre la impedancia en serie y la de salida $\mathbf{Z}$:

$$
\text{a)}\ \ \mathbf{Z} = R \parallel \frac{1}{j\omega C} = \frac{R}{1 + j\omega RC},
\qquad
\mathbf{H} = \frac{\mathbf{Z}}{j\omega L + \mathbf{Z}}
$$

$$
\text{b)}\ \ \mathbf{Z} = R + j\omega L,
\qquad
\mathbf{H} = \frac{\mathbf{Z}}{\dfrac{1}{j\omega C} + \mathbf{Z}}
$$

*Solución.*
a) Al multiplicar por $1 + j\omega RC$:

$$
\mathbf{H}(\omega) = \frac{R}{R + j\omega L(1 + j\omega RC)} = \frac{R}{R - \omega^2 RLC + j\omega L}
$$

b) Al multiplicar por $j\omega C$:

$$
\mathbf{H}(\omega) = \frac{j\omega RC - \omega^2 LC}{1 - \omega^2 LC + j\omega RC}
$$

*Verificación.*
Casos límite.
En a), con $\omega \to 0$ la bobina es un cortocircuito y el capacitor un circuito abierto, $\mathbf{V}_o = \mathbf{V}_i$ y $\mathbf{H} = R/R = 1$; con $\omega \to \infty$ el capacitor cortocircuita la salida y el término $-\omega^2 RLC$ lleva $\mathbf{H}$ a 0: un pasabajas de segundo orden.
En b), con $\omega \to 0$ el capacitor abre el circuito y $\mathbf{H} = 0$; con $\omega \to \infty$ es un cortocircuito, $\mathbf{H} \to (-\omega^2 LC)/(-\omega^2 LC) = 1$: un pasaaltas.
Con datos supuestos $R = 1\,\Omega$, $L = 1\,\text{H}$, $C = 1\,\text{F}$ y $\omega = 1\,\text{rad/s}$, en a) $\mathbf{Z} = 1 \parallel (-j1) = 0.5 - j0.5\,\Omega$ y el divisor da $(0.5 - j0.5)/(0.5 + j0.5) = -j$, lo mismo que la fórmula, $1/(1 - 1 + j)$; en b) el divisor da $(1 + j)/(-j + 1 + j) = 1 + j$, y la fórmula, $(j - 1)/(1 - 1 + j) = 1 + j$.
